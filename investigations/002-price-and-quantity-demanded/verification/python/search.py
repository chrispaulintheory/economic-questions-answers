"""Read tracked source only at the specified revision."""
import subprocess,os,re
rev='0747db1a64949b3b1d744fa76eb46898fca7d518'
for key in ['Giffen','Afriat',r'\b(WARP|SARP|GARP)\b','Slutsky','Shephard','gross.?substitute','revealed','income.effect','compensated','hicksian','walras','Marshallian','inferior','normal.good','aggregation','elasticity','rationaliz','preference','budget','utility','demand','equilibrium','substitution']:
    r=subprocess.run(['git','grep','-ilE',key,rev,'--','book','exams','papers','ledger'],cwd=os.environ['FE_READ_ONLY'],text=True,capture_output=True)
    assert r.returncode in {0,1}
    files=r.stdout.replace(rev+':','').splitlines()
    print(key,len(files),'files. First eight:',*files[:8])
