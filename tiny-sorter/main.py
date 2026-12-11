import os
a=os.listdir('/input')[0]
open('/output/'+a[:-2]+'out','wb').write(b'\n'.join(sorted(open('/input/'+a,'rb').read().split(b'\n')[:-1])+[b'']))