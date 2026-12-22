"""Create manuscript with a vector ReportLab figure and LaTeX equations."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import re, os, sys, subprocess,math,shutil,pypandoc
from pypdf import PdfReader
here=Path(__file__).resolve().parent
os.chdir(here)
tmp=here/'tmp/pdfs'
out=here/'output/pdf'
for d in (tmp,out):d.mkdir(parents=True,exist_ok=True)
ink='#153443'
teal='#027365'
rust='#b94f23'
slate='#446386'
paper='#f0f5f6'
def figure():
    c=canvas.Canvas('witness.pdf',pagesize=(480,154),invariant=1)
    c.setTitle('Witness displacements in the parallel frame')
    def label(x,y,msg,size=9,tone=ink,align='left',font='Helvetica'):
        c.setFont(font,size);c.setFillColor(HexColor(tone))
        {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,msg)
    def line(x,y,a,b,tone,lw=.6):
        c.setLineWidth(lw);c.setStrokeColor(HexColor(tone));c.line(x,y,a,b)
    def dot(x,y,tone,r=2):
        c.setFillColor(HexColor(tone));c.circle(x,y,r,stroke=0,fill=1)
    label(6,138,'Sampling along a maximizing geodesic',11,ink,font='Helvetica-Bold')
    dot(293,141,teal);label(300,138,'knot',9,teal)
    dot(339,141,rust);label(346,138,'sample',9,rust)
    c.setFillColor(HexColor('#e0efed'));c.circle(405,141,6,stroke=0,fill=1)
    label(415,138,'witness set',9,ink)
    x=lambda i: 29+70*i
    y=79
    dx=[0,8,-11,9,10,-12,0]; dy=[0,11,-7,-14,9,3,0]
    for i in range(1,6):
        c.setFillColor(HexColor('#e0efed'));c.circle(x(i),y,20,stroke=0,fill=1)
    line(29,y,449,y,teal,1.25)
    for i in range(1,7):
        line(x(i-1)+dx[i-1],y+dy[i-1],x(i)+dx[i],y+dy[i],rust,1.3)
    for i in range(7):
        dot(x(i),y,teal,2.7)
        if i and i<6:dot(x(i)+dx[i],y+dy[i],rust,2.5)
    label(29,59,'start',9,ink,'center');label(449,59,'end',9,ink,'center')
    for i in (2,3):
        c.setDash(2,2);line(x(i)+dx[i],y+dy[i],x(i)+dx[i],35,rust)
        line(x(i),y,x(i),36,teal); c.setDash()
        line(x(i),39,x(i)+dx[i],39,rust,.9)
    line(x(2)-11,33,x(3)+9,33,ink)
    for a in (x(2)-11,x(3)+9):line(a,30,a,36,ink)
    label(203,21,'shifted time step',9,ink,'center')
    line(x(2),115,x(3),115,teal)
    for i in (2,3):line(x(i),112,x(i),118,teal)
    label(204,120,'equal step',9,teal,'center')
    line(275,16,413,16,slate);line(413,16,409,19,slate);line(413,16,409,13,slate)
    label(344,21,'proper time along the reference path',8,slate,'center')
    c.showPage();c.save()
figure()
for name in ('PROOF',):
    s=Path(name+'.md').read_text()
    s=s[s.index('## 1. '):]
    s=s.replace('’',"'").replace('–','--')
    s=s.replace('adafe5cc831ef47037e85308c44b45272b0d0076','adafe5cc831e')
    # The tables are set directly in TeX at natural width.
    def table(m):
        x=[r.strip().strip('|').split('|') for r in m[0].splitlines()]
        n=len(x[0])
        def row(y):return ' & '.join(z.strip() for z in y)+r' \\'
        return '\n\n'+r'\begin{center}\small\begin{tabular}{'+'r'*n+r'}\toprule'+'\n'+row(x[0])+'\n'+r'\midrule'+'\n'+'\n'.join(row(y) for y in x[2:])+'\n'+r'\bottomrule\end{tabular}\end{center}'+'\n\n'
    s=re.sub(r'(?m)(?:^\|.*\|\n)+',table,s)
    t=subprocess.run([pypandoc.get_pandoc_path(),'-f','markdown+tex_math_single_backslash+raw_tex-smart','-t','latex','--wrap=none'],input=s,text=True,check=True,capture_output=True).stdout
    t=t.replace(r'\subsection{',r'\mainhead{').replace(r'\subsubsection{',r'\subsec{')
    t=re.sub(r'\\phantomsection\\label\{[^}]+\}',r'',t)
    t=re.sub(r'(\\tag\{[^}]+\})\s*\\end\{split\}',r'\\end{split}\1',t)
    t=t.replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
    t=t.replace(r'-\/-','--')
    t=t.replace('Their volumes are at least',r'''\begin{figure}[htb]
\centering\includegraphics[width=.98\linewidth]{witness.pdf}
\caption{Parallel-frame coordinates along the reference geodesic, with one transverse direction shown. Choosing any sample in each witness set changes the time step by the difference of the two endpoint shifts. These changes sum to zero. The path search requires only the order and count weights.}
\end{figure}
Their volumes are at least''')
    Path(name+'.tex').write_text(t)
Path('PC3956.tex').write_text(r'''\documentclass[11pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage[margin=1in,top=0.96in,bottom=0.98in,headheight=15pt]{geometry}
\usepackage{amsmath,amssymb,lmodern,microtype,graphicx,xcolor,booktabs,enumitem,fancyhdr,titlesec}
\usepackage[pdfencoding=auto]{hyperref}
\definecolor{ink}{HTML}{153443}\definecolor{teal}{HTML}{027365}
\hypersetup{colorlinks=true,urlcolor=teal,linkcolor=teal,pdftitle={Recovering a curved spacetime slab from one finite order}}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\small\color{teal}PC-3956\quad/\quad Gravitation}
\fancyhead[R]{\sffamily\small\color{ink}Causal order and spacetime reconstruction}
\fancyfoot[R]{\sffamily\small\color{teal}\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\newcommand{\mainhead}[1]{\section*{#1}}
\newcommand{\subsec}[1]{\subsection*{#1}}
\titleformat{\section}{\sffamily\bfseries\Large\color{ink}}{}{0pt}{}
\titleformat{\subsection}{\sffamily\bfseries\large\color{teal}}{}{0pt}{}
\titlespacing*{\section}{0pt}{12pt}{5pt}
\titlespacing*{\subsection}{0pt}{10pt}{3pt}
\setlist{leftmargin=1.4em,topsep=3pt,itemsep=2pt,parsep=0pt}
\newcommand{\tightlist}{}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
\emergencystretch=2em\raggedbottom
\clubpenalty=5000\widowpenalty=5000\displaywidowpenalty=5000
\begin{document}
{\sffamily\color{ink}\bfseries\fontsize{22}{25}\selectfont Recovering a curved spacetime slab\\from one finite order\par}
\vspace{5pt}
{\small\sffamily\color{teal}PC-3956\qquad Causal sets\hfill 22 December 2026\par}
\vspace{5pt}
{\small\textbf{Abstract.}\enspace A finite causal order and a known Poisson density determine a directed time array by a cubic-time path algorithm. For smooth four-dimensional synchronous slabs with bounded geometry, the uniform error on sampled proper times is \(O(h)\) with high probability, where \(h=(A\log\rho/\rho)^{1/4}\). This covers near-null pairs, cut loci and both time boundaries. All continua passing the same count and coverage tests agree to \(O(h)\) in squared-interval distortion. We construct a smooth diffeomorphism matching their metrics to \(O(h^{2/3})\) and their curvature tensors to \(O(h^{1/4})\) in uniform norm. We also give a finite smooth-model search on a class of time-dependent torus metrics, a spatial reconstruction for ultrastatic slabs, a quantitative total variation lower bound at one fixed intensity, and an alternative derivation of Braun's exact identifiability conclusion.\par}
\input{PROOF.tex}
\end{document}
''')
for _ in range(2):
    cp=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory='+str(tmp),'PC3956.tex'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if cp.returncode:print(cp.stdout[-1700:]);sys.exit(cp.returncode)
src=tmp/'PC3956.pdf'
print('pages',len(PdfReader(src).pages))
shutil.copyfile(src,out/'PC3956.pdf')
