import sys
with open("test_out.txt","w") as f:
    f.write("py ok\n")
    f.write(repr(sorted(k for k in globals().keys() if not k.startswith('__')))+"\n")
