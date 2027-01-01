"""One row per video: key | youtube id | instagram position | chapter | hook 1 | hook 2 | cover question |
caption question | caption hint | comment prompt | two topic hashtags.   ~ is a line break."""
ROWS = """
no-real-roots|Opz-4SfkH0w|14|Quadratic Equations|No real roots?|p = ?|x² − px + 1 = 0|||
no-solution|EjjiMHS3yu8|15|Linear Equations|Solution|gayab?! 👻|2x + y = 3~4x + 2y = 5|||
graph-zeroes|syRUcLbZxEU|16|Polynomials|Graph dekho,|zeroes gino! 🎯|−2 aur 0 ke beech~kitne zeroes?|||
lcm-hcf|IlTxxKdB2Ao|17|Real Numbers|LCM = HCF?|Kaise? 🤯|Dono numbers~kaise honge?|||
mangoes|ICoVWZVDH1A|18|Linear Equations|Kitne aam? 🥭|5 marks!|A ke paas? B ke paas?|||
volume-ratio|PQTEXWNNDV8|19|Surface Area & Volume|3 shapes,|1 ratio! 🧠|Cylinder : Cone : Sphere~= ?|||
missing-frequency|T5gs6gBkPuw|20|Statistics|f₁ aur f₂|missing! 🔍|Mean = 91, total = 150|||
ghost|pMPrDZR0YLs|21|Linear Equations|18 = 5?! 🤯|x, y gayab 👻|Iska matlab kya hai?|18 = 5 kaise ho sakta hai? Equations solve karte waqt x aur y dono gayab ho gaye! Iska matlab kya hai?|a₁/a₂ = b₁/b₂ ≠ c₁/c₂ check karo|infinitely many solutions kab hote hain?|#linearequations #mathstricks
similarity-de|xIgWZhuS9VI|22|Triangles|Similarity|ka jadoo ✨|DE = ?|△ABC mein ∠C = 90° aur DE ⊥ AB. AD = 3 cm, DC = 2 cm, BC = 12 cm, to DE = ?|Pehle Pythagoras se AB nikalo, phir AA similarity|DE kitna aaya?|#triangles #similartriangles
tangent-tp|Mqyy50sSbQE|23|Circles|Tangent ka|scene sorted 😎|Chord 8 cm, radius 5 cm~TP = ?|PQ 8 cm ki chord hai, circle ki radius 5 cm. P aur Q par tangents T par milte hain. TP = ?|Pythagoras + similarity|TP ki length kitni aayi?|#circles #tangent
income|MqUS9Ruz8EI|24|Linear Equations|Income|kitni hai? 🤑|Income 8 : 7~Kharcha 19 : 16|A aur B ki income 8 : 7 mein hai, kharcha 19 : 16 mein. Dono ₹1250 bachate hain. Dono ki income kitni hai?|Income − Kharcha = Savings|A aur B ki income batao|#linearequations #wordproblem
insulin|RG0Xep87Smc|25|Biology: Hormones|Sugar ka|boss kaun? 🤔|Blood sugar control~karne wala hormone?|Blood sugar level kaunsa hormone control karta hai? (A) Thyroxine (B) Adrenaline (C) Insulin (D) Growth hormone|Ye hormone pancreas se nikalta hai|A, B, C ya D?|#controlandcoordination #hormones
fertilisation|pP6BkBchJD8|26|Biology: Reproduction|Fertilisation|kahan? 🤔|Uterus, Ovary~ya Oviduct?|Human beings mein fertilisation normally kahan hota hai? (A) Uterus (B) Ovary (C) Oviduct (D) Vagina|Implantation aur fertilisation ki jagah alag hoti hai, confuse mat hona|A, B, C ya D?|#biology #reproduction
a-plus-c|cYWh7rbHubY|27|Polynomials|a + c = b?|Zeroes batao! 🤯|f(x) = ax² + bx + c|f(x) = ax² + bx + c mein agar a + c = b ho, to zeroes kya honge?|b ki jagah (a + c) rakho aur factorise karo|dono zeroes likho|#polynomials #zeroesofpolynomial
nephron|f5SAA61g4uE|28|Biology: Life Processes|Blood filter|kaun karta? 🩸|Nephron ka~kaunsa part?|Nephron ka kaunsa part blood filter karta hai? (A) Collecting duct (B) Glomerulus (C) Loop of Henle (D) Ureter|Bowman's capsule ke andar dekho|A, B, C ya D?|#lifeprocesses #nephron
photosynthesis|R16XBJbBVpc|29|Biology: Life Processes|Sahi order|kya hai? 🌿|Photosynthesis ke~3 steps|Photosynthesis mein kaunsa step pehle hota hai: light absorption, water ka splitting, ya CO₂ ka reduction?|Bina light ke kahani shuru hi nahi hoti|sahi order likho|#lifeprocesses #photosynthesis
pentagon|yF8NlxlOYEM|30|Linear Equations|Ghar jaisa|pentagon 🏠|Perimeter = 21 cm~3x − 5y = ?|Pentagon ABCDE mein BCDE rectangle hai aur perimeter 21 cm hai. 3x − 5y = ?|Rectangle ki opposite sides equal hoti hain|3x − 5y kitna aaya?|#linearequations #mathstricks
equal-circles|aUepllwWI6s|31|Circles|2 circles,|1 tangent ⭕|DO′ / CO = ?|Do equal circles X par touch karte hain aur AC ek tangent hai. O′D ⊥ AC ho to DO′/CO = ?|△AO′D aur △AOC similar hain|ratio batao|#circles #similartriangles
isosceles|OXuu5e9QyAQ|32|Circles|BC bisect|kaise? 🔺|AB = AC~Prove karo!|AB = AC wala triangle ek circle ko circumscribe karta hai. Prove karo ki BC point of contact par bisect hota hai|External point se circle par dono tangents equal hote hain|proof ka pehla step kya hoga?|#circles #tangent
trig-proof|PEtDfA-z6JU|33|Trigonometry|Prove karo!|LHS = RHS ✍️|cos⁴A + sin²A~= sin⁴A + cos²A|Prove karo: cos⁴A + sin²A = sin⁴A + cos²A|cos²A = 1 − sin²A|aapne LHS se shuru kiya ya RHS se?|#trigonometry #trigonometricidentities
two-dice|fSsl_SpNa1Y|34|Probability|5 aayega|ya nahi? 🎲|2 dice, 3 sawaal|Do dice ek saath throw kiye. Probability batao: (i) 5 kisi par na aaye (ii) 5 kam se kam ek baar aaye (iii) 5 dono par aaye|Total outcomes = 36|teeno answers likho|#probability #mathstricks
bpt-twice|eToxEsH3vaE|35|Triangles|BPT do baar|lagao! 🎯|AD / DE = ?|AB = 2 cm, AC = 8 cm, PB ∥ CF aur DP ∥ EF, to AD/DE = ? (a) 3/4 (b) 1/3 (c) 1/4 (d) 2/3|BC = AC − AB nikalna mat bhoolna|a, b, c ya d?|#triangles #bpttheorem
sun-altitude|yvevHuK8knQ|36|Trigonometry|Shadow =|Height? ☀️|Sun ka altitude?|Tower ki shadow uski height ke barabar hai. Sun ke altitude ka supplement kitna hoga?|Supplement matlab 180° − angle, yahin galti hoti hai|supplement batao, altitude nahi!|#trigonometry #heightsanddistances
protractor|UAAqHPFgJ3A|37|Areas of Circles|Protractor ka|radius? 📐|Perimeter = 72 cm|Protractor ka perimeter 72 cm hai. Radius kitni hogi?|Perimeter = πr + 2r, seedhi line mat bhoolna|radius kitni aayi?|#areasrelatedtocircles #mathstricks
minute-hand|C4kfmqwvRN0|38|Areas of Circles|Minute hand|ka area? ⏰|8:05 se 8:25 tak~Length 14 cm|Clock ki minute hand 14 cm lambi hai. 8:05 se 8:25 tak kitna area sweep karegi?|20 minutes = 120°|area cm² mein batao|#areasrelatedtocircles #areaofsector
cot-a|4O38dbQ2ncU|39|Trigonometry|Bina triangle|solve karo! ⚡|cot A = 12/5~(sin A + cos A) cosec A = ?|cot A = 12/5 hai, to (sin A + cos A) cosec A = ?|Bracket kholo: 1 + cot A banega|answer kitna aaya?|#trigonometry #mathstricks
six-power-n|hPf-xq7xsQw|41|Real Numbers|6ⁿ ke end|mein 0? 🤔|Assertion Reason|Assertion: 6ⁿ kabhi 0 par end nahi hota. Reason: aⁿ kabhi 0 par end nahi hota. Sahi option kaunsa?|a = 10 rakh kar Reason check karo|a, b, c ya d?|#realnumbers #assertionreason
irrational-sum|GR7fEjekxcI|42|Real Numbers|Irrational +|Irrational = ? 🤯|Rational ya irrational?|Do irrational numbers ka sum kya hoga: hamesha irrational, ya kabhi rational bhi?|√2 + (−√2) try karo|ek example likho|#realnumbers #irrationalnumbers
equal-roots|lYutpsLu80Q|43|Quadratic Equations|Equal roots|ki condition? 🎯|ax² + bx + c = 0|ax² + bx + c = 0 ke roots real aur equal kab hote hain? (a) b² < 4ac (b) b² = 4ac (c) 4ac ≤ b² (d) 4ac < b²|Discriminant D = b² − 4ac|a, b, c ya d?|#quadraticequations #discriminant
sum-minus-nine|npqCvKkcpII|44|Polynomials|Polynomial|banao! ✍️|Sum = −9, ek zero = 2|Zeroes ka sum −9 hai aur ek zero 2 hai. Polynomial kaunsa hoga?|Pehle doosra zero nikalo, phir product|polynomial likho|#polynomials #mathsmcq
k-nine-trap|zem2g76R5QQ|45|Linear Equations|k = 9 likha?|Trap hai! 😱|2x + 3y = 5~6x + ky = 15|2x + 3y = 5 aur 6x + ky = 15 ka no solution kab hoga? (a) k = 9 (b) k ≠ 9 (c) k = ±9 (d) no value of k|c₁/c₂ zaroor check karo|a, b, c ya d?|#linearequations #mathsmcq
perimeter-graph|s7ExRFoCxNQ|46|Coordinate Geometry|Graph se|perimeter? 📍|A(1, 3), B(−1, 0), C(4, 0)|A(1, 3), B(−1, 0) aur C(4, 0) wale triangle ka perimeter kitna hai?|Distance formula teen baar lagao|perimeter batao|#coordinategeometry #distanceformula
two-cot|WhYfu78Go88|47|Trigonometry|30 second|challenge! 🔥|sin A = √3/2~2cot²A − 1 = ?|sin A = √3/2 hai, to 2cot²A − 1 = ? (a) 5 (b) −1/3 (c) 1/3 (d) 2√3 − 1|sin 60° = √3/2|a, b, c ya d?|#trigonometry #mathsmcq
sec-tan|NlIZg3ji4b8|48|Trigonometry|θ ko|gayab karo! 🤯|3x = sec θ, 3/x = tan θ~4(x² − 1/x²) = ?|3x = sec θ aur 3/x = tan θ, to 4(x² − 1/x²) = ? (a) 4/9 (b) 4/3 (c) 1/9 (d) 1/3|sec²θ − tan²θ = 1|a, b, c ya d?|#trigonometry #mathsmcq
lambda|6CaJZJsVAzI|49|Triangles|λ = 2 mat|likh dena! 🔺|BC = λ PQ|AP = 2 cm, PB = 4 cm, AQ = 3 cm, QC = 6 cm. BC = λPQ ho to λ = ? (a) 3 (b) 6 (c) 2 (d) 4|AP/PB nahi, AP/AB lena hai|a, b, c ya d?|#triangles #similartriangles
perimeter-ratio|gsP78feR3b0|50|Triangles|Perimeter ka|ratio? 🔺|DE ∥ BC~AD : DB = 1 : 2|DE ∥ BC aur AD : DB = 1 : 2. Perimeter △ABC : perimeter △ADE = ? (a) 1:2 (b) 1:4 (c) 1:3 (d) 3:1|AB = AD + DB, aur ratio ka order dhyan se dekho|a, b, c ya d?|#triangles #similartriangles
two-alpha|9wap8yzOX-0|51|Polynomials|Naya polynomial|banao! ✍️|6x² − 7x − 3~Zeroes: 2α aur 2β|α aur β 6x² − 7x − 3 ke zeroes hain. Zeroes 2α aur 2β wala polynomial banao|Sum double hoga, product 4 guna|apna polynomial likho|#polynomials #zeroesofpolynomial
one-by-alpha|5hNrb4ouwWs|52|Polynomials|α aur 1/α|k = ? ⚠️|4x² − 17x + k − 4|α aur 1/α, 4x² − 17x + k − 4 ke zeroes hain. k = ?|α × 1/α = 1, yaani product = 1|k kitna aaya?|#polynomials #zeroesofpolynomial
graph-parallel|Ug38fNO7nNY|53|Polynomials|Axis ke|parallel? 📈|Kitne zeroes honge?|Graph (i) y-axis ke parallel ho (ii) x-axis ke parallel ho, to kitne zeroes honge?|Dekho graph x-axis ko kitni baar kaat-ta hai|dono answers likho|#polynomials #graphofpolynomial
three-points|ycP3i7KvoHc||Polynomials|3 points,|zeroes kitne? 🤔|(−3, 0), (0, 2), (3, 0)|||
touch-axis|XZfQMI8SkQM|54|Polynomials|Graph ne|touch kiya! 🎯|x² − 4x + k~k = ?|x² − 4x + k ka graph x-axis ko sirf touch karta hai. k = ?|Touch matlab equal zeroes, yaani D = 0|k kitna aaya?|#polynomials #discriminant
sin-sec|5UNCDXPrTdo|55|Trigonometry|sin A × ? = 1|Pehchano! 🤔|cos C, sec C,~cosec C ya cot C?|△ABC mein ∠B = 90°. sin A × (C ka trigonometric ratio) = 1. Kaunsa ratio? (a) cos C (b) sec C (c) cosec C (d) cot C|sin A ko pehle C ke ratio mein likho|a, b, c ya d?|#trigonometry #mathsmcq
green-ball|0NVYZFtSmX8|56|Probability|Green ball|hai hi nahi! 😂|3 red, 4 black, 1 white|Bag mein 3 red, 4 black aur 1 white ball hai. Green ball nikalne ki probability? (a) 1/8 (b) 1/2 (c) 0 (d) 3/8|Jo ho hi nahi sakta, woh impossible event|a, b, c ya d?|#probability #mathsmcq
class-size|_IqaRBn0e38|57|Statistics|Class size|5 ya 6? 😱|19 – 24|Classes 1–6, 7–12, 13–18, 19–24, 25–30 hain. 4th class ka size kitna hai?|Pehle classes ko continuous banao|5 ya 6?|#statistics #mathsmcq
car-wheel|8eXHLM25yco|58|Areas of Circles|Wheel kitni|baar ghuma? 🚗|132 km, diameter 42 cm|Car ke wheel ka diameter 42 cm hai. 132 km chalne mein wheel kitne chakkar lagayega? (a) 10⁴ (b) 10⁵ (c) 10⁶ (d) 10³|Ek chakkar = circumference, aur km ko cm mein badlo|a, b, c ya d?|#areasrelatedtocircles #mathsmcq
hurdle-race|JzG5HxAbt1w|59|Statistics|Kitne athletes|fast nikle? 🏃|14.6 second se kam time|150 athletes ne 110 m hurdle race daudi. Table dekh kar batao, 14.6 second se kam time kitno ne liya? (a) 11 (b) 71 (c) 82 (d) 130|Upar ki saari frequencies jodo|a, b, c ya d?|#statistics #mathsmcq
two-cubes|W_xJDv3fiCM|60|Surface Area & Volume|2 cubes|jod do! 🧊🧊|Diagonal = 10√3 cm~Surface area = ?|Cube ka diagonal 10√3 cm hai. Do aise cubes end to end jode, to naye solid ka surface area kitna hoga?|Jude hue faces count nahi hote, aur unit cm² hai|area batao, unit ke saath|#surfaceareasandvolumes #mathsmcq
wire-square|0oXwXrdfY_k|61|Areas of Circles|Circle se|square! ⭕|Radius = 28 cm~Diagonal = ?|28 cm radius wale circle ki wire se ek square banaya. Square ka diagonal? (a) 44 cm (b) 176 cm (c) 44√2 cm (d) 88 cm|Wire ki length same rehti hai|a, b, c ya d?|#areasrelatedtocircles #mathsmcq
tangent-trap|RSB926g5tto|62|Circles|3 cm likha?|Galat! 😱|AQ = ?|Circle ki radius 4 cm hai aur A circumference se 5 cm door hai. Tangent AQ = ? (a) √65 cm (b) 8 cm (c) 4 cm (d) 3 cm|OA 5 nahi hai! OA = 4 + 5|a, b, c ya d?|#circles #tangent
max-min|QlQ9kkIBu28|63|Polynomials|Max kitne?|Min kitne? 🤔|Quadratic ke zeroes|Quadratic polynomial ke maximum aur minimum kitne zeroes ho sakte hain?|x² + 1 ka graph sochna|max aur min dono likho|#polynomials #zeroesofpolynomial
negative-zero|ePj5pLWR_24||Polynomials|Ek zero dusre|ka negative 😈|4x² − (8k² − 40k)x − 9~k = ?|||
subtract|Vr4yZmoxESI||Polynomials|Kya subtract|karein? ➖|x² − 5x + 4~3 ko zero banao|||
one-zero|9BQNkYcGCNs||Polynomials|1 zero hai,|a = ? ⚡|ax² − 3(a − 1)x − 1|||
surd-zeroes|AVYd8nRJHX4||Polynomials|Root wale|zeroes! ✍️|5 + 2√3 aur 5 − 2√3|||
parabola|HMSXehYdiGo||Polynomials|Ulta|parabola? 🙃|a positive ya negative?|||
which-poly|tasirh2qxX0||Polynomials|Sahi polynomial|kaunsa? 🎯|Zeroes: −2/3 aur 2/3|||
reciprocal-sum|PFiK3Y2NDts||Polynomials|Zeroes nikale|bina karo! ⚡|x² + x + 1~1/α + 1/β = ?|||
how-many-poly|Wa5Q8eWUlBg||Polynomials|Kitne|polynomials? 🤯|Zeroes: −3 aur 5|||
x2-minus-1|GkxQLTCviSk||Polynomials|5 second|challenge! ⚡|x² − 1~α + β = ?|||
add|ElM3Nh72ll4||Polynomials|Kya add|karein? ➕|x² − 5x + 4~3 ko zero banao|||
reciprocal|5qbQ_OS8niA||Polynomials|Ulte zeroes!|k = ? 🔄|5x² + 13x + k|||
find-ab|kEBmoXr76yY||Polynomials|a aur b|nikalo! 🎯|x² + (a + 1)x + b~Zeroes: 2 aur −3|||
k-from-zero|c_MKLPwVmHk||Polynomials|Ek zero 2,|k = ? ⚡|x² + 3x + k|||
tricky-c|q3hbEr0mfeg||Polynomials|Tricky|sawaal! 🤯|(α + 1)(β + 1) = 0~c = ?|||
metal-acid||9|Chemistry: Metals|Kaunsi gas|nikli? 💨|Metal + Acid → ?|||
functional-group||10|Chemistry: Carbon|Group|pehchano! 🕵️|Ethanol ka~functional group?|||
sodium||11|Chemistry: Metals|Tel mein kyun|chhupaya? 🛢️|Sodium + Kerosene|||
ethene||12|Chemistry: Carbon|Single ya|double? 👀|Unsaturated kaun?|||
neutral-ph||13|Chemistry: Acids & Bases|Na acid,|na base! 😎|pH = ?|||
bleaching||S1|Chemistry: Acids & Bases|Kapde safed|kaise? 👕|Bleaching powder~kaise banta hai?|||
ph-litmus||S2|Chemistry: Acids & Bases|Litmus ka|game! 🧪|pH 2, 7, 10|||
because-trick||S3|Chemistry: Assertion Reason|1 word ka|jugaad! 🔥|Assertion + Reason|||
zinc-copper||S4|Chemistry: Reactions|Chal hatt,|meri jagah! 😏|Zn + CuSO₄ → ?|||
similar-x||S5|Triangles|10 second|mein x! 🫰|△ABC ∼ △PQR~x = ?|||
carbon||S6|Chemistry: Carbon|Na dega,|na lega! 🤝|Carbon covalent~bond kyun?|||
circle-aqb||S7|Circles|2 rules,|khel khatam 💥|∠BQR = 70°~∠AQB = ?|||
mode-demand||S8|Statistics|Mean, median|ya mode? 🤔|Demand kaun batayega?|||
bpt-x||S9|Triangles|DE ∥ BC?|BPT lagao! 🎯|x = ?|||
"""
F = "key yt ig chapter h1 h2 cq q hint cta tags".split()
DATA = []
for r in ROWS.strip().splitlines():
    p = r.split("|")
    DATA.append(dict(zip(F, p + [""] * (len(F) - len(p)))))
assert len({d["key"] for d in DATA}) == len(DATA)
