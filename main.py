"""Entry for make.fun bounty: The Honest Excuse."""
import os
TEXT='I missed the deadline because I spent the last hour making the status update sound like progress instead of making progress.'
def main():
 out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(out,exist_ok=True)
 open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT+"\n")
 print(TEXT)
if __name__=="__main__":main()
