import os,re,glob
i=glob.glob(os.getenv('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0];o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(o,exist_ok=True);open(o+'/'+i.split('/')[-1][:-2]+'out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(i,'rb').read()))))+'\n')
