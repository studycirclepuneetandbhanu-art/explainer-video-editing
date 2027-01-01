"""Writes output/<video>_description.txt for every video."""
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','output')
N='Puneet and Bhanu Study Circle'
V={
'01_volume_ratio':dict(
 hook='Cylinder, Cone और Sphere… volume का ratio सिर्फ 2 मिनट में! 🧠🔥',
 body='Class 10 वालो, ये 5 marks वाला question exam का favourite है 💯\nRadius same, height = diameter. अब बताओ तीनों की volume का ratio? 🤔\n\n1️⃣ h = 2r लिखो\n2️⃣ तीनों के volume formulas लगाओ\n3️⃣ π और r³ cancel करो ✂️\n4️⃣ LCM लो और simplest form बनाओ',
 cta='💬 Video देखने से पहले अपना answer comment करो 👇',
 tags='#class10maths #surfaceareaandvolumes #cbseclass10 #boardexam #volumeratio',extra='#mensuration #ncertmaths #class10boards #importantquestions #mathstricks #studyreels',
 t=['Cylinder : Cone : Sphere का Volume Ratio 🧠 5 Marks पक्के! | Class 10 #shorts','Volume Ratio का जुगाड़ 🔥 Surface Area & Volumes Class 10 #shorts'],
 yt='A cylinder and a cone have the same radius of base, and height equal to the diameter of the base. A sphere of the same radius is taken. Find the ratio of the volumes of cylinder, cone and sphere. Full solution in Hindi + English.\nAnswer: 3 : 1 : 2 ✅',
 pin='Answer 3 : 1 : 2 ✅ किस-किस का पहली बार में सही आया? 🙋 नीचे बताओ 👇'),
'02_mangoes':dict(
 hook='🥭 A और B के पास कितने आम? दिमाग का दही या एकदम मक्खन? 😎',
 body='CBSE का 5 marks वाला word problem, जिसमें बच्चे equation बनाते हुए फँस जाते हैं 😵\n\n👉 B दे 30 आम, तो A के पास B से दुगने\n👉 A दे 10 आम, तो B के पास A से तिगुने\n\n1️⃣ A = x, B = y मानो\n2️⃣ दो equations बनाओ\n3️⃣ Elimination लगाओ और answer निकालो ✅',
 cta='💬 तुम्हारे हिसाब से A और B के पास कितने आम थे? Comment करो 👇',
 tags='#class10maths #linearequations #cbseclass10 #boardexam #wordproblem',extra='#eliminationmethod #ncertmaths #class10boards #importantquestions #mathsteacher #studyreels',
 t=['आम वाला सवाल 🥭 5 Marks एकदम मक्खन! | Class 10 Linear Equations #shorts','Word Problem से डर? 😎 ये trick देखो | Class 10 Maths #shorts'],
 yt='A and B have a certain number of mangoes. A says to B, "If you give me 30 of your mangoes, I will have twice as many as left with you." B says to A, "If you give me 10, I will have thrice as many as left with you." How many mangoes does each have? Solved by elimination in Hindi + English.\nAnswer: A = 34, B = 62 ✅',
 pin='Check करो 🥭 34 + 30 = 64 = 2 × 32 ✅ और 62 + 10 = 72 = 3 × 24 ✅ किसका answer match हुआ? 👇'),
'03_lcm_hcf':dict(
 hook='LCM = HCF?! 🤯 99% बच्चे इस MCQ पर गलत tick लगा देते हैं ❌',
 body='दो numbers का LCM और HCF बराबर हो, तो numbers कैसे होंगे?\n\n(A) Prime  (B) Co-prime  (C) Composite  (D) Equal\n\nEasy भी है और tricky भी 😏 Proof के साथ पूरा logic video में 👇\nLCM × HCF = a × b 💡',
 cta='💬 पहले अपना option comment करो, फिर video देखो! A, B, C या D? 👇',
 tags='#class10maths #realnumbers #cbseclass10 #mathsmcq #lcmandhcf',extra='#boardexam #ncertmaths #class10boards #trickyquestions #mathstricks #studyreels',
 t=['LCM = HCF? 99% गलत करते हैं 🤯 | Class 10 Real Numbers MCQ #shorts','दिमाग हिला देने वाला MCQ 🔥 LCM और HCF equal? #shorts'],
 yt='The LCM and HCF of two rational numbers are equal, then the numbers must be: (A) prime (B) co-prime (C) composite (D) equal. Class 10 Real Numbers MCQ with proof in Hindi + English.\nAnswer: (D) equal ✅',
 pin='✏️ Board correction: "b = by" की जगह b = ky पढ़ें. Final answer same है: (D) equal ✅ आपने कौन सा option चुना था? 👇'),
'04_graph_zeros':dict(
 hook='Graph देखो, answer ठोको! 🎯 −2 से 0 के बीच कितने zeroes? 👀',
 body='Polynomials का MCQ जो दिखता easy है, पर जल्दबाज़ी में गलत हो जाता है 😬\n\n💡 याद रखो: graph जहाँ x-axis को काटे, वही zero है ✂️\n\n(A) 0  (B) 1  (C) 2  (D) None of these',
 cta='💬 तुम्हारा answer क्या है? 10 second में comment करो ⏱️👇',
 tags='#class10maths #polynomials #cbseclass10 #mathsmcq #zeroesofpolynomial',extra='#boardexam #ncertmaths #class10boards #graphquestions #mathstricks #studyreels',
 t=['Graph देखो Answer ठोको 🎯 Zeroes of Polynomial | Class 10 MCQ #shorts','99% यहाँ गलती करते हैं ❌ Polynomials Graph MCQ Class 10 #shorts'],
 yt='The graph of y = f(x), where f(x) is a polynomial in x, is given. Find the number of zeroes lying between −2 and 0. Class 10 Polynomials MCQ explained in Hindi + English.\nAnswer: (C) 2 ✅',
 pin='Trick 💡 Graph x-axis को जितनी बार काटे, उतने zeroes. −2 से 0 के बीच 2 cuts ✅ आपने कितने गिने थे? 👇'),
'05_no_solution':dict(
 hook='Solution गायब?! 👻 2x + y = 3 और 4x + 2y = 5 का सीन समझो',
 body='Linear Equations का ये MCQ सिर्फ 3 ratios का खेल है 😎\n\n1️⃣ a₁/a₂ निकालो\n2️⃣ b₁/b₂ निकालो\n3️⃣ c₁/c₂ से compare करो\n\n(A) No solution  (B) 1 solution  (C) 2 solutions  (D) Infinite solutions',
 cta='💬 आपसे होगा या नहीं होगा? 😏 Option comment करो 👇',
 tags='#class10maths #linearequations #cbseclass10 #mathsmcq #boardexam',extra='#parallellines #nosolution #ncertmaths #class10boards #mathstricks #studyreels',
 t=['Solution गायब? 👻 1 Mark पक्का | Linear Equations Class 10 MCQ #shorts','2x+y=3, 4x+2y=5 कितने solutions? 🤔 Class 10 Maths #shorts'],
 yt='The system of equations 2x + y = 3 and 4x + 2y = 5 has: (A) no solution (B) 1 solution (C) 2 solutions (D) infinite solutions. Ratio method explained in Hindi + English.\nAnswer: (A) no solution, because a₁/a₂ = b₁/b₂ ≠ c₁/c₂ (parallel lines) ✅',
 pin='याद रखो 📌 a₁/a₂ = b₁/b₂ ≠ c₁/c₂ → Parallel lines → No solution 👻 अब बताओ, तीनों ratios equal हों तो? 👇'),
'06_no_real_roots':dict(
 hook='No Real Roots का सीन क्या है? 🤨 99% बच्चे यहाँ गलती करेंगे!',
 body='x² − px + 1 = 0 के roots real नहीं हैं, तो p की value क्या होगी? 🤔\n\n💡 बस एक condition: D < 0\n\n(A) p > 2  (B) p < −2  (C) p = 2  (D) −2 < p < 2\n\nRange निकालने का तरीका number line के साथ देखो 👀',
 cta='💬 A, B, C या D? पहले comment, फिर video 👇',
 tags='#class10maths #quadraticequations #cbseclass10 #mathsmcq #boardexam',extra='#discriminant #realroots #ncertmaths #class10boards #mathstricks #studyreels',
 t=['No Real Roots का सीन 🤨 Quadratic Equations MCQ | Class 10 #shorts','D < 0 वाला hot question 🔥 99% गलत करते हैं | Class 10 #shorts'],
 yt='If no roots of the equation x² − px + 1 = 0 is real, then: (A) p > 2 (B) p < −2 (C) p = 2 (D) −2 < p < 2. Class 10 Quadratic Equations MCQ solved with the discriminant in Hindi + English.\nAnswer: (D) −2 < p < 2 ✅',
 pin='D > 0 → 2 distinct real roots\nD = 0 → equal roots\nD < 0 → no real roots ✅ Screenshot ले लो 📸 आपका answer क्या था? 👇'),
'07_bpt_triangle':dict(
 hook='Triangle वाला सवाल? Easy Peasy! 🍋😎',
 body='DE ∥ BC दिखते ही दिमाग में एक ही चीज़ आनी चाहिए: BPT! 💡\n\nAD = x + 1, DB = x − 2, AE = x + 2, EC = x − 3, तो x = ?\n\n1️⃣ AD/DB = AE/EC\n2️⃣ Cross multiply ✖️\n3️⃣ x² से x² cancel ✂️\n4️⃣ x निकालो 🎯',
 cta='💬 अपना answer comment करो: 1, 0.5, −2 या −0.5? 👇',
 tags='#class10maths #triangles #cbseclass10 #bpttheorem #mathsmcq',extra='#thalestheorem #boardexam #ncertmaths #class10boards #mathstricks #studyreels',
 t=['DE ∥ BC? सीधा BPT लगाओ 😎 Class 10 Triangles MCQ #shorts','Triangle वाला Easy Peasy 🍋 Basic Proportionality Theorem #shorts'],
 yt='In the given figure DE ∥ BC, AD = x + 1, DB = x − 2, AE = x + 2, EC = x − 3, then x equals: (A) 1 (B) 0.5 (C) −2 (D) −0.5. Basic Proportionality Theorem (Thales) solution in Hindi + English.\nAnswer: (B) 0.5 ✅',
 pin='BPT 📌 DE ∥ BC हो तो AD/DB = AE/EC. Answer key: (B) 0.5 ✅ किसका match हुआ? 👇'),
'08_similar_triangles':dict(
 hook='Similar Triangles, चुटकी में! 🫰 Exam का डर? हम हैं ना 💪',
 body='△ABC ~ △PQR, तो x = ? 🔺\n\n💡 Similar मतलब sides proportion में:\nAB/PQ = BC/QR = AC/PR\n\nबस values रखो और cross multiply करो ✖️\n\n(A) 2.5 cm  (B) 3 cm  (C) 2.75 cm  (D) 3.5 cm',
 cta='💬 Mentally solve करके option comment करो 🧠👇',
 tags='#class10maths #similartriangles #cbseclass10 #mathsmcq #boardexam',extra='#triangles #cpst #ncertmaths #class10boards #mathstricks #studyreels',
 t=['Similar Triangles चुटकी में 🫰 Class 10 MCQ | x = ? #shorts','△ABC ~ △PQR 🔺 1 Mark पक्का! Class 10 Triangles #shorts'],
 yt='△ABC ~ △PQR. AB = 6 cm, BC = 4 cm, PQ = 4.5 cm, QR = x. The value of x is: (A) 2.5 cm (B) 3 cm (C) 2.75 cm (D) 3.5 cm. Solved in Hindi + English.\nAnswer: (B) 3 cm ✅',
 pin='6/4.5 = 4/x → x = 3 cm ✅ अगला MCQ किस chapter से चाहिए? 👇'),
'09_circle_tangent':dict(
 hook='Circle Theorem का भौकाल! 💥 ∠AQB निकाल पाओगे?',
 body='Tangent, chord, parallel lines… सब एक ही question में 😵‍💫\nपर सिर्फ 2 rules से खेल खतम 😎\n\n1️⃣ Alternate interior angles\n2️⃣ Alternate segment theorem\n➕ Triangle का angle sum 180°\n\n(A) 25°  (B) 50°  (C) 30°  (D) 40°',
 cta='💬 ∠BQR = 70° है, तो ∠AQB = ? Comment करो 👇',
 tags='#class10maths #circles #cbseclass10 #mathsmcq #tangent',extra='#circletheorems #alternatesegmenttheorem #boardexam #ncertmaths #class10boards #studyreels',
 t=['Circle Theorem का भौकाल 💥 ∠AQB = ? | Class 10 Circles MCQ #shorts','Tangent + Chord = 2 rules में खतम 😎 Class 10 Maths #shorts'],
 yt='If PQR is a tangent to a circle at Q whose centre is O, AB is a chord parallel to PR and ∠BQR = 70°, then ∠AQB is equal to: (A) 25° (B) 50° (C) 30° (D) 40°. Class 10 Circles MCQ explained in Hindi + English.\nAnswer: (D) 40° ✅',
 pin='70° + 70° + ∠AQB = 180° → ∠AQB = 40° ✅ Alternate segment theorem पहले से पता था? 👇'),
'10_mode_demand':dict(
 hook='Mean, Median या Mode? 🤔 Confusion आज खतम! ✅',
 body='Market में कौन सा item demand में है, ये कौन बताएगा? 🛒\n\n📊 Mean = average\n📍 Median = middle value\n🔥 Mode = सबसे ज़्यादा बार आने वाला\n\n(A) Mean  (B) Median  (C) Mode  (D) Mean and median',
 cta='💬 Trend में क्या है? 😏 अपना option comment करो 👇',
 tags='#class10maths #statistics #cbseclass10 #mathsmcq #meanmedianmode',extra='#centraltendency #boardexam #ncertmaths #class10boards #mathstricks #studyreels',
 t=['Mean, Median या Mode? Confusion खतम ✅ | Class 10 Statistics MCQ #shorts','Demand में क्या है? 🛒 ये MCQ गलत मत करना! Class 10 #shorts'],
 yt='The measure of central tendency that would be best suited to determine the consumer item in demand is: (A) mean (B) median (C) mode (D) mean and median. Class 10 Statistics MCQ explained in Hindi + English.\nAnswer: (C) mode ✅',
 pin='Demand = सबसे ज़्यादा बिकने वाला = MODE 🔥 ✅ अब बताओ: shoe shop वाला कौन सा size ज़्यादा मँगवाएगा, mean या mode? 👟👇'),
}
for k,v in V.items():
    yt=v['tags'].split()
    open(f'{OUT}/{k}_description.txt','w').write(f"""=== INSTAGRAM REEL CAPTION ===
{v['hook']}

{v['body']}

{v['cta']}
📌 SAVE करो, exam से पहले revision में काम आएगा
🚀 SHARE करो अपने class group में
🔔 FOLLOW करो {N} को, रोज़ ऐसे important questions के लिए

{v['tags']}

Extra hashtags to swap in: {v['extra']}

=== YOUTUBE SHORTS TITLE (pick one) ===
1. {v['t'][0]}
2. {v['t'][1]}

=== YOUTUBE SHORTS DESCRIPTION ===
{v['yt']}
Subscribe to {N} for more important questions 🔔
#shorts {v['tags']}

=== PINNED COMMENT ===
{v['pin']}
""")
