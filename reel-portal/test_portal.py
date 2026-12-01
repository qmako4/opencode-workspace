"""Offline smoke test. No remote models, no real media."""
import http.client, json, os, pathlib, subprocess, sys, tempfile, time, unittest

BASE=pathlib.Path(__file__).resolve().parent

class TestPortal(unittest.TestCase):
    def test_upload(self):
        with tempfile.TemporaryDirectory(dir=BASE) as tmp:
            root=pathlib.Path(tmp);env=dict(os.environ,REEL_PORTAL_ROOT=str(root/"jobs"),REEL_PORTAL_CONFIG_ROOT=str(root/"config"),REEL_PORTAL_PORT="18787")
            env.pop("CODESPACE_NAME",None)
            secret=subprocess.check_output([sys.executable,str(BASE/"server.py"),"--password"],env=env,text=True).strip()
            process=subprocess.Popen([sys.executable,str(BASE/"server.py")],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            cookie=""
            def send(method,path,body=None,headers=None,auth=True):
                conn=http.client.HTTPConnection("127.0.0.1",18787,timeout=6)
                h={"X-Reel-Request":"1",**(headers or {})}
                if auth and cookie: h["Cookie"]=cookie
                if isinstance(body,dict):body=json.dumps(body).encode();h["Content-Type"]="application/json"
                conn.request(method,path,body,h)
                r=conn.getresponse();result=(r.status,r.read(),dict(r.getheaders()));conn.close();return result
            try:
                for i in range(40):
                    try:
                        if send("GET","/health")[0]==200:break
                    except OSError:time.sleep(.1)
                self.assertEqual(send("GET","/api/jobs",auth=False)[0],401)
                rc,_,headers=send("POST","/api/login",{"password":secret})
                self.assertEqual(rc,200);cookie=headers["Set-Cookie"].split(";")[0]
                rc,b,_=send("POST","/api/jobs",{})
                self.assertEqual(rc,201);jid=json.loads(b)["id"];path="/api/jobs/"+jid
                rc,b,_=send("POST",path+"/file",{"name":"../../video.mov","size":7,"kind":"raw"})
                self.assertEqual(rc,201);f=json.loads(b)
                self.assertNotIn("/",f["name"])
                self.assertEqual(send("POST",path+"/finish",{})[0],400)
                self.assertEqual(send("POST",path+"/chunk",b"abc",{"X-File-ID":f["id"],"X-Offset":"1"})[0],400)
                self.assertEqual(send("POST",path+"/chunk",b"abc",{"X-File-ID":f["id"],"X-Offset":"0"})[0],200)
                self.assertEqual(send("POST",path+"/chunk",b"defg",{"X-File-ID":f["id"],"X-Offset":"3"})[0],200)
                self.assertEqual((root/"jobs"/jid/"raw"/f["name"]).read_bytes(),b"abcdefg")
                rc,b,_=send("POST",path+"/finish",{})
                self.assertEqual(rc,200);self.assertEqual(json.loads(b)["status"],"ready")
                self.assertIn("hybrid-saas-reel-editor",json.loads(b)["prompt"])
                output=root/"jobs"/jid/"output";(output/"final.mp4").write_bytes(b"12345678")
                self.assertEqual(send("GET","/download/"+jid+"/final.mp4",auth=False)[0],401)
                rc,b,_=send("GET","/download/"+jid+"/final.mp4",headers={"Range":"bytes=2-4"})
                self.assertEqual((rc,b),(206,b"345"))
                self.assertEqual(send("GET","/download/"+jid+"/../../job.json")[0],404)
                self.assertEqual(send("GET","/")[0],200)
            finally:
                process.terminate();process.communicate(timeout=5)

if __name__=="__main__":unittest.main()
