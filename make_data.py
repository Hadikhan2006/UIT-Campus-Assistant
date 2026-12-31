from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph as P, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle as S
C=colors.HexColor; base=getSampleStyleSheet()
T=S("t",parent=base["Heading1"],fontSize=18,textColor=C("#1e3a8a"),spaceAfter=8)
SUB=S("s",parent=base["Normal"],fontSize=11,textColor=C("#475569"),spaceAfter=10)
H=S("h",parent=base["Heading2"],fontSize=13,textColor=C("#2563eb"),spaceAfter=6)
H3=S("h3",parent=base["Heading3"],fontSize=11,textColor=C("#0f172a"),spaceAfter=4)
B=S("b",parent=base["Normal"],fontSize=9.5,leading=13.5,spaceAfter=6)
c8=S("c",parent=B,fontSize=8,leading=10,spaceAfter=0); w8=S("w",parent=c8,textColor=colors.whitesmoke,fontName="Helvetica-Bold")
def table(rows,widths,head,fill,grid):
    t=Table([[P(str(x),w8 if i==0 else c8) for x in r] for i,r in enumerate(rows)],colWidths=widths,repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),C(head)),('BACKGROUND',(0,1),(-1,-1),C(fill)),('GRID',(0,0),(-1,-1),.5,C(grid)),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t
def build(path,title,note,story):
    def foot(c,d):
        c.setFont("Helvetica",7.5); c.setFillColor(C("#64748b"))
        c.drawString(36,20,"Student AI course project. Not an official UIT University document. "+note); c.drawRightString(576,20,str(d.page))
    SimpleDocTemplate(path,pagesize=letter,leftMargin=36,rightMargin=36,topMargin=36,bottomMargin=36,title=title).build(story,onFirstPage=foot,onLaterPages=foot)

# code|title|credits|units
sem={
1:["CSC-101|Introduction to Computing|3|Computer systems;Number systems;Operating system basics;Internet and web;Computing and society","CSC-102|Programming Fundamentals|4|Problem solving and flowcharts;Data types and operators;Selection and loops;Functions and arrays;Pointers and files","ASC-116|Applied Physics|3|Electrostatics;DC circuits;Magnetism;Semiconductors;Waves and optics","HSC-121|Communication Skills|3|Communication process;Listening and speaking;Presentations;Group discussion;Professional etiquette","HSC-102/103|Islamic Studies / Ethics|2|Foundations;Moral values;Social responsibility;Professional ethics;Contemporary issues"],
2:["CSC-103|Object Oriented Programming|4|Classes and objects;Encapsulation;Inheritance;Polymorphism;Exceptions and templates","CSC-108|Discrete Structures|3|Logic and proofs;Sets and functions;Counting;Relations;Graphs and trees","CSC-111|Digital Logic Design|3|Number codes;Boolean algebra;Combinational circuits;Sequential circuits;Registers and counters","ASC-111|Calculus and Analytical Geometry|3|Limits;Differentiation;Applications of derivatives;Integration;Analytical geometry","HSC-111|English Composition and Comprehension|3|Grammar;Reading comprehension;Paragraph writing;Essay writing;Editing","HSC-105|Pakistan Studies|2|Historical background;Independence movement;Constitution;Geography;Economy and society"],
3:["CSC-201|Data Structures and Algorithms|4|Arrays and linked lists;Stacks and queues;Trees;Graphs;Searching and sorting","CSE-101|Software Engineering Principles|3|Software processes;Agile methods;Requirements and design overview;Testing overview;Maintenance","ASC-112|Linear Algebra|3|Matrices;Linear systems;Vector spaces;Eigenvalues;Linear transformations","HSC-211|Technical and Business Writing|3|Technical style;Emails and memos;Reports;Proposals;Documentation","CSC-204|Database Systems|4|ER modelling;Relational model;SQL;Normalization;Transactions"],
4:["CSC-303|Computer Organization and Assembly Language|4|Processor organization;Instruction sets;Addressing modes;Procedures and stack;Memory and I/O","CSC-301|Design and Analysis of Algorithms|3|Asymptotic analysis;Divide and conquer;Greedy methods;Dynamic programming;NP-completeness","CSE-202|Software Requirements Engineering|3|Elicitation;Analysis and modelling;Specification (SRS);Validation;Requirements management","ASC-211|Multivariate Calculus|3|Vectors;Partial derivatives;Multiple integrals;Vector fields;Theorems of vector calculus","CSC-304|Artificial Intelligence|4|Intelligent agents;Search;Knowledge representation;Machine learning basics;Applications","HSC-110|Civics and Community Engagement|2|Citizenship;Rights and duties;Diversity;Community needs;Service project"],
5:["CNS-301|Computer Networks|4|Network models;Data link layer;IP and routing;TCP and UDP;Application protocols","CSE-203|Software Design and Architecture|4|Design principles;UML;Design patterns;Architectural styles;Quality attributes","CSC-203|Operating Systems|4|Processes and threads;Scheduling;Synchronization and deadlocks;Memory management;File systems","ASC-201|Probability and Statistics|3|Descriptive statistics;Probability;Random variables;Distributions;Hypothesis testing","Elective|Domain Elective I|3|"],
6:["CSE-301|Software Construction and Development|3|Coding standards;Version control;APIs and reuse;Debugging;Refactoring","CNS-302|Information Security|3|Security goals;Cryptography;Authentication;Software vulnerabilities;Security management","MSC-203|Principles of Management|3|Planning;Organizing;Leading;Controlling;Decision making","CSE-401|Parallel and Distributed Computing|3|Parallel architectures;Threads;Message passing;Distributed systems;Performance","CSE-304|Software Project Management|3|Planning;Estimation;Scheduling;Risk management;Team management","Elective|Domain Elective II|3|"],
7:["CSE-303|Software Quality Engineering|3|Quality models;Reviews and inspections;Test design;Test automation;Metrics","MSC-301|Technopreneurship|3|Ideas and opportunities;Business model;Market validation;Funding;Pitching","Elective|Domain Elective III|3|","Elective|Domain Elective IV|3|","Elective|Domain Elective V|3|","CSE-496|Capstone Project I|3|"],
8:["HSC-311|Computing Professional Practices|3|Professional ethics;Computing law;Intellectual property;Privacy;Social impact","MSC-202|Principles of Marketing|3|Marketing concept;Consumer behaviour;Segmentation;Marketing mix;Digital marketing","Elective|Domain Elective VI|3|","CSC-497|Capstone Project II|3|"]}
R="I II III IV V".split()
s=[P("UIT UNIVERSITY",T),P("<b>BS SOFTWARE ENGINEERING: REGULATIONS AND COURSE SYLLABUS</b><br/>Faculty of Computing Sciences, Karachi",SUB),
P("<b>1. PROGRAMME STRUCTURE</b>",H),P("• <b>Duration:</b> 4 years, 8 semesters<br/>• <b>Total credit hours (as published by UIT):</b> 141, with 45 courses plus a final year project<br/>• <b>Internship:</b> after semester 4, listed with 3 credit hours",B),
P("<b>2. ASSESSMENT (SAMPLE RULES)</b>",H),P("• Sessional work 30 marks, midterm 20 marks, final exam 50 marks<br/>• Pass mark 50%. Minimum attendance 75%.",B)]
for n,cs in sem.items():
    s.append(P(f"<b>{n+2}. SEMESTER {n}</b>",H))
    for c in cs:
        code,name,cr,u=c.split("|")
        body="<br/>".join(f"• <b>Unit {R[i]}:</b> {x}" for i,x in enumerate(u.split(";"))) if u else ("Supervised team software project." if "Capstone" in name else "Elective chosen from the courses offered by the department.")
        s.append(KeepTogether([P(f"<b>Course Code: {code} | {name}</b> | Credits: {cr}",H3),P(body,B)]))
build("data/syllabus/bs_software_engineering_syllabus.pdf","UIT BS Software Engineering Syllabus","Course list from uitu.edu.pk; unit topics and rules are sample.",s)

depts=[("Department of Computer Science","Faculty of Computing Sciences","BS Software Engineering, BS Computer Science, BS Artificial Intelligence, BS Data Science, BS Cyber Security, MS Computer Science","Dr. Sample Ahmed","Software Engineering studies how to analyse user requirements, then design, build and test software that meets them. It is a 4-year programme of 141 credit hours."),
("Department of Electrical Engineering","Faculty of Engineering and Technology","BE Electrical Engineering (Electronic and Power), BE Computer Systems, MS Electrical Engineering","Dr. Sample Raza","Covers electronics, power and computer systems."),
("Department of Engineering Technology","Faculty of Engineering and Technology","BS Computer Engineering Technology, BS Software Engineering Technology","Mr. Sample Imran","Practice-oriented technology degrees with field training."),
("Department of Management and Social Sciences","Faculty of Management and Social Sciences","BBA, BS Accounting and Finance, MBA","Dr. Sample Sana","Covers business, accounting and social sciences.")]
s=[P("UIT University Departments and Programmes",T),P("Official Directory Layout, Project Edition (2026-2027)",B),P("UIT University, ST-13, Block 7, Gulshan-e-Iqbal, Abul Hasan Isphahani Road, Karachi 75300.",B)]
for i,(n,f,p,h,o) in enumerate(depts,1):
    s+=[P(f"<b>{i}. {n}</b>",H),P(f"<b>Faculty:</b> {f}<br/><b>Programmes:</b> {p}<br/><b>Head (sample):</b> {h}<br/><b>Overview:</b> {o}",B)]
build("data/departments/departments_overview.pdf","UIT Departments","Departments and programmes from uitu.edu.pk; heads are sample names.",s)

fac=[["Faculty Name","Department","Designation","Room","Email","Office Hours"]]+[[n,d,r,m,n.split()[-1].lower()+"@example.edu",h] for n,d,r,m,h in [
("Dr. Sample Ahmed","Computer Science","Professor and HOD","CS-101","Mon/Wed 2-4 PM"),("Dr. Sample Hina","Computer Science","Associate Professor","CS-104","Tue/Thu 10-12"),("Mr. Sample Bilal","Computer Science","Assistant Professor","CS-108","Mon/Fri 3-5 PM"),("Ms. Sample Fatima","Computer Science","Lecturer","CS-110","Wed/Fri 11-1"),("Mr. Sample Usman","Computer Science","Lecturer","CS-112","Tue 2-4 PM"),("Ms. Sample Ayesha","Computer Science","Lab Instructor","LAB-2","Daily 12-1 PM"),("Dr. Sample Raza","Electrical Engineering","Professor and HOD","EE-201","Mon/Wed 10-12"),("Mr. Sample Imran","Engineering Technology","Assistant Professor","ET-15","Thu 2-4 PM"),("Dr. Sample Sana","Management and Social Sciences","Professor and HOD","MS-301","Tue/Fri 2-4 PM"),("Ms. Sample Zara","Management and Social Sciences","Lecturer","MS-305","Wed 10-12")]]
build("data/faculty/faculty_directory.pdf","UIT Faculty Directory","All names and contacts are sample data.",[P("UIT University Faculty Directory and Contact Information",T),P("Sample list of faculty, departments, rooms and contacts",H),table(fac,[100,90,95,45,130,80],"#1e3a8a","#f8fafc","#cbd5e1")])

books="""Software Engineering, 10th ed.|Ian Sommerville|Software Engineering|978-0133943030
Software Engineering: A Practitioner's Approach, 9th ed.|Pressman, Maxim|Software Engineering|978-1259872976
Software Requirements, 3rd ed.|Wiegers, Beatty|Requirements|978-0735679665
Design Patterns|Gamma, Helm, Johnson, Vlissides|Design|978-0201633610
Clean Architecture|Robert C. Martin|Design|978-0134494166
Software Architecture in Practice, 4th ed.|Bass, Clements, Kazman|Design|978-0136886099
Domain-Driven Design|Eric Evans|Design|978-0321125217
Clean Code|Robert C. Martin|Construction|978-0132350884
Code Complete, 2nd ed.|Steve McConnell|Construction|978-0735619678
Refactoring, 2nd ed.|Martin Fowler|Construction|978-0134757599
The Pragmatic Programmer, 20th Anniversary ed.|Thomas, Hunt|Construction|978-0135957059
Test-Driven Development: By Example|Kent Beck|Quality|978-0321146533
Continuous Delivery|Humble, Farley|DevOps|978-0321601919
The Mythical Man-Month|Frederick P. Brooks|Management|978-0201835953
Introduction to Algorithms, 4th ed.|Cormen, Leiserson, Rivest, Stein|Algorithms|978-0262046305
Database System Concepts, 7th ed.|Silberschatz, Korth, Sudarshan|Databases|978-0078022159
Operating System Concepts, 10th ed.|Silberschatz, Galvin, Gagne|Systems|978-1119320913
Computer Networks, 5th ed.|Tanenbaum, Wetherall|Networks|978-0132126953
Artificial Intelligence: A Modern Approach, 4th ed.|Russell, Norvig|AI|978-0134610993
Discrete Mathematics and Its Applications, 8th ed.|Kenneth H. Rosen|Mathematics|978-1259676512
Head First Design Patterns, 2nd ed.|Freeman, Robson|Design|978-1492078005
Patterns of Enterprise Application Architecture|Martin Fowler|Design|978-0321127426
Working Effectively with Legacy Code|Michael Feathers|Construction|978-0131177055
The Clean Coder|Robert C. Martin|Professional Practice|978-0137081073
Site Reliability Engineering|Beyer, Jones, Petoff, Murphy|DevOps|978-1491929124
The DevOps Handbook|Kim, Humble, Debois, Willis|DevOps|978-1942788003
Peopleware, 3rd ed.|DeMarco, Lister|Management|978-0321934116
Deep Learning|Goodfellow, Bengio, Courville|AI|978-0262035613""".split("\n")
rows=[["Book Title","Author","Category","Rack","Avail/Total","ISBN"]];tot=av=0
for i,l in enumerate(books):
    t,a,cat,isbn=l.split("|"); n=12+i%5*4; a_=n-3-i%4; tot+=n; av+=a_
    rows.append([t,a,cat,f"SE-{i+1:02d}",f"{a_}/{n}",isbn])
build("data/library/library_catalog.pdf","UIT Library Catalog","Copies and racks are sample data.",[P("UIT University Library: Software Engineering Catalog",T),P(f"<b>LIBRARY INVENTORY SUMMARY (SAMPLE):</b> {len(books)} titles, {tot} copies, {av} available, {tot-av} issued.",B),Spacer(1,8),table(rows,[165,120,75,40,45,95],"#0f766e","#f0fdf4","#99f6e4")])

ex=[["Date","Time","Programme","Sem","Subject Code and Name","Exam Hall"]]
for n,days in [(1,[11,13,15]),(3,[12,14,16]),(5,[11,13,15]),(7,[12,14])]:
    core=[c for c in sem[n] if not c.startswith("Elective")]
    for d,c in zip(days,core):
        k=c.split("|"); ex.append([f"{d}-Jan-2027","9:30 AM - 12:30 PM" if n in(1,3) else "1:30 - 4:30 PM","BSSE",n,f"{k[0]} {k[1]}",f"Hall {n}"])
s=[P("Office of the Controller of Examinations, UIT University",T),P("BS Software Engineering: Final Examination Schedule, Fall 2026 (Sample)",H),P("<b>Important Instructions:</b>",H),P("1. Bring your university ID card and admit slip.<br/>2. Phones, smartwatches and programmable calculators are not allowed.<br/>3. Arrive 30 minutes early. No entry more than 15 minutes after the start.",B),P("<b>Timetable Schedule:</b>",H),table(ex,[65,95,62,30,205,60],"#991b1b","#fef2f2","#fca5a5")]
build("data/exams/exam_schedule.pdf","UIT Exam Schedule","Dates, times and halls are sample data.",s)

import json
json.dump({"semesters":{n:[dict(zip(("code","name","credits","units"),c.split("|"))) for c in v] for n,v in sem.items()},"faculty":[dict(zip(fac[0],r)) for r in fac[1:]],"books":[dict(zip(rows[0],r)) for r in rows[1:]],"exams":[dict(zip(ex[0],r)) for r in ex[1:]],"departments":[dict(zip(("name","faculty","programmes","head","overview"),d)) for d in depts]},open("data/campus.json","w"),indent=1)

# Sample notices
notes=[{"date":"01-Dec-2026","title":"Final exam timetable released","text":"Fall 2026 finals for BS Software Engineering begin on 11 January 2027."},
       {"date":"15-Dec-2026","title":"Library book returns","text":"Return all issued books before your first final paper."},
       {"date":"20-Dec-2026","title":"Capstone progress review","text":"Capstone groups should bring a working demo and report to their supervisor."}]
import os
os.makedirs("data/notices",exist_ok=True)
build("data/notices/notices.pdf","UIT Notices","All notices are sample data.",[P("UIT University Notice Board",T)]+[x for n in notes for x in (P(n["title"],H),P(n["date"]+": "+n["text"],B))])
d=json.load(open("data/campus.json")); d["notices"]=notes; json.dump(d,open("data/campus.json","w"),indent=1)
