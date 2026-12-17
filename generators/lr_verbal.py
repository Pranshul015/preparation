"""Verbal reasoning for the LR section: conclusions, assumptions, courses of action, cause and effect, arguments,
assertion-reason, probably true/false, critical reasoning, and computed selection-criteria sets. Written for this bank."""
import datetime as dt
from common import Bank, p, esc, NAMES

def five(kind):
    k = {"c": ("conclusion", "follows", "follow"), "a": ("assumption", "is implicit", "are implicit"), "x": ("course of action", "follows", "follow"), "g": ("argument", "is strong", "are strong")}[kind]
    n, s1, s2 = k
    return [f"Only {n} I {s1}", f"Only {n} II {s1}", f"Either {n} I or II {s1}", f"Neither {n} I nor II {s1}", f"Both {n}s I and II {s2}"]

IDX = {"I": 0, "II": 1, "E": 2, "N": 3, "B": 4}

# statement | I | II | answer (I, II, E, N, B)
SC = """Regular exercise reduces the risk of heart disease. Many young professionals in cities do not exercise at all. | Many young professionals in cities face a higher risk of heart disease than those who exercise regularly. | All people who exercise are free from heart disease. | I
The bank has announced that interest on fixed deposits will fall by half a per cent from next month. | Depositors will earn less on new fixed deposits from next month. | The bank is about to close. | I
All the trains to Nashik were cancelled today due to heavy rain on the tracks. | No one could travel from Mumbai to Nashik today. | The rain affected train services to Nashik today. | II
Only students who score above 80 per cent will be eligible for the scholarship. Ravi scored 78 per cent. | Ravi is not eligible for the scholarship. | Ravi did not study hard. | I
Every member of the club must pay the annual fee before March. Meena has not paid the fee and it is April. | Meena has not met the club's fee rule. | Meena will be expelled from the club. | I
The government has made helmets compulsory for both riders and pillion passengers on two-wheelers. | Pillion passengers without helmets are breaking the rule. | Helmets are not needed in cars. | I
The library will remain closed on all public holidays. Tomorrow is a public holiday. | The library will be closed tomorrow. | The library is open on all other days. | I
Some of the employees have been working from home since the office was renovated. | All employees will work from home permanently. | The office renovation affected where some employees work. | II
The price of onions has risen sharply after unseasonal rain damaged the crop. | Damage to the crop has contributed to higher onion prices. | Onion prices will never fall again. | I
None of the students in the class has failed the mathematics test. | Every student in the class passed the mathematics test. | The test was very easy. | I
The museum allows free entry to children below twelve years of age. Arun is ten years old. | Arun can enter the museum free. | Arun's parents must pay for his entry. | I
The new metro line has reduced travel time between the two suburbs from one hour to twenty minutes. | Commuters between the two suburbs can now travel faster. | Road traffic between the suburbs has disappeared. | I
A survey shows that 70 per cent of the town's residents read a newspaper daily. | Some residents of the town do not read a newspaper daily. | Newspapers are the main source of news for all residents. | I
All the doctors in the hospital are on duty during the emergency drill. Dr Rao is a doctor in the hospital. | Dr Rao is on duty during the emergency drill. | Dr Rao is the head of the hospital. | I
Rainfall this year was 30 per cent below normal in the district. | The district received less rain than usual this year. | Farmers in the district will receive compensation. | I
Either the match will be played in Pune or it will be cancelled. The Pune stadium is under repair and cannot host matches. | The match will be cancelled. | The match will be played in another city. | I"""

SA = """The school has decided to start a counselling cell for students. | Some students may need counselling support. | Students do not talk to their parents. | I
'Buy two shirts and get one free' — an advertisement by a clothing store. | Customers are attracted by free offers. | The store is losing money on shirts. | I
The municipal corporation has asked citizens to use water carefully this summer. | Water supply may be short this summer. | Citizens will follow the corporation's request to some extent. | B
'Carry an umbrella; the weather office has forecast rain.' — A mother to her son. | The weather forecast is likely to be reliable. | Her son has an umbrella. | I
The company will hire fifty fresh graduates this year and train them for six months. | Fresh graduates need training before they can work effectively. | Experienced workers are not available at all. | I
Please submit your application online; paper forms will not be accepted. | Applicants have access to the internet. | Paper forms are difficult to process. | I
The government has reduced the tax on electric vehicles to encourage their use. | A lower tax can make electric vehicles more attractive to buyers. | All petrol vehicles will be banned soon. | I
The college has made attendance of 75 per cent compulsory for appearing in exams. | Attendance helps students learn better. | Students would attend less if it were not compulsory. | B
'Use our toothpaste for whiter teeth in seven days.' — An advertisement. | People want whiter teeth. | Other toothpastes do not clean teeth. | I
The airline has started an extra daily flight between Pune and Delhi. | There is enough demand for an additional flight on this route. | Trains between Pune and Delhi will stop running. | I
To reduce traffic jams, the city has decided to build a flyover at the busy junction. | The flyover will help ease traffic at the junction. | Traffic jams occur only at that junction. | I
The hospital has asked visitors to wear masks inside the building. | Masks can reduce the spread of infection. | Visitors will refuse to wear masks. | I
The library has extended its timings till 10 pm during the exam season. | Students would use the library in the late evening during exams. | The library has too few books. | I
'Do not lean out of the window.' — A notice in a train. | Leaning out of the window can be dangerous. | Passengers read notices. | B
The finance minister announced a new savings scheme with a higher interest rate for senior citizens. | Senior citizens prefer safe savings options. | Young people do not save money. | I
The company has asked its staff to switch off lights and computers before leaving. | Doing so will help reduce electricity costs. | The staff usually stay late. | I
The state plans to open a medical college in every district by 2030. | More doctors are needed in the state. | Students from districts cannot study elsewhere. | I
'Admissions are open; seats are limited.' — Notice outside a coaching centre. | Students will want to join the centre. | The centre is the best in the city. | I"""

COA = """Many students in a rural district drop out of school after class eight because the nearest high school is twenty kilometres away. | The government should open high schools closer to these villages. | Students who drop out should be fined. | I
Several cases of food poisoning have been reported after a wedding feast in a town. | The health department should collect food samples and examine the caterer's kitchen. | All weddings in the town should be banned. | I
The number of road accidents on a highway stretch has risen sharply due to speeding. | Speed cameras should be installed on the stretch and fines strictly collected. | The highway should be closed permanently. | I
A company finds that many customers complain about late deliveries. | The company should study its delivery process to find the causes of delay. | The company should stop taking orders from distant places altogether. | I
A large number of fake currency notes have been found in circulation in a city. | Banks should be alerted and given machines to detect fake notes. | All currency notes in the city should be withdrawn. | I
The water level in the city's main reservoir has fallen to a ten-year low before the monsoon. | The municipal corporation should start rationing water supply. | Citizens should be asked to avoid wasting water. | B
Students of a college have complained that the canteen food is unhygienic. | The college should inspect the canteen and enforce hygiene standards. | The canteen should be shut and students asked to bring food from home forever. | I
A factory has been found dumping untreated waste into a river. | The pollution control board should take action against the factory under the law. | All factories on the river bank should be shut immediately. | I
Many senior citizens in a city find it difficult to use online banking. | Banks should run simple training sessions for senior citizens. | Banks should stop all online services. | I
Heavy rain has flooded low-lying areas of a town, and many families are stranded. | The administration should send rescue teams and set up relief camps. | The town should be relocated to another place. | I
A survey shows that most employees of a firm feel overworked. | The firm should review workloads and hire more staff if needed. | All employees should be given a month's leave immediately. | I
A popular tourist spot is littered with plastic waste every weekend. | Dustbins should be placed and littering should be fined. | Tourists should be banned from the spot. | I
There has been a sudden rise in dengue cases in a locality. | The civic body should carry out fogging and remove stagnant water. | Residents should be asked to leave the locality. | I
Results show that many students in the state are weak in mathematics. | Teachers should be given training in better methods of teaching mathematics. | Mathematics should be removed from the syllabus. | I
The price of tomatoes has risen sharply in the city due to a crop failure in nearby districts. | Traders should be allowed to bring tomatoes from other states. | People should be told never to eat tomatoes. | I
A popular website crashed during an online sale because of heavy traffic. | The company should increase its server capacity before the next sale. | The company should stop holding online sales. | I"""

# cause/effect: two statements; answer letter: C1 (I causes II), C2 (II causes I), IC (independent causes), IE (effects of independent causes), CC (effects of a common cause)
CE_OPTS = ["Statement I is the cause and statement II is its effect", "Statement II is the cause and statement I is its effect", "Both statements I and II are independent causes",
           "Both statements I and II are effects of independent causes", "Both statements I and II are effects of some common cause"]
CE_IDX = {"C1": 0, "C2": 1, "IC": 2, "IE": 3, "CC": 4}
CE = """The government increased the price of petrol by ten rupees a litre. | Bus fares in the city were raised the next week. | C1
Many shops in the market have closed early this week. | A curfew has been declared in the area due to violence. | C2
The prices of vegetables have risen sharply this month. | Many people in the city have reduced their consumption of vegetables. | C1
Heavy rains lashed the state for three days. | Schools and colleges in the state remained closed, and several trains were cancelled. | C1
The company recorded a sharp fall in profits this year. | The company's chairman was awarded a prize for social work. | IE
Several students fell ill after eating in the hostel mess. | The hostel warden has been suspended pending an inquiry. | C1
The sale of air conditioners has risen sharply. | The demand for cold drinks has gone up this month. | CC
The bank reduced its interest rates on home loans. | More people applied for home loans this quarter. | C1
The river has overflowed its banks. | Many villages along the river have been flooded. | C1
The number of tourists visiting the hill station has fallen this year. | The main road to the hill station was damaged by landslides. | C2
The examination paper was leaked a day before the test. | The examination has been cancelled and will be held again. | C1
Many farmers in the region have switched from rice to millets. | The water table in the region has fallen sharply. | C2
The prices of gold have risen to a record high. | The government has launched a new scheme for school uniforms. | IE
The temperature in the city crossed 45 °C today. | Many people suffered from heatstroke in the city today. | C1
Attendance at the stadium was very low for the match. | Ticket prices for the match were doubled. | C2
Schools in the district reported a sharp rise in absenteeism. | Hospitals in the district reported many cases of viral fever. | CC"""

ARG = """Should mobile phones be banned in college classrooms? | Yes. Phones distract students and reduce attention in class. | No. Everyone uses mobile phones these days. | I
Should voting be made compulsory in India? | Yes. Higher turnout would make elected governments more representative. | No. Forcing people to vote goes against individual freedom and may lead to careless voting. | B
Should all children learn a second language at school? | Yes. Learning another language improves communication and opens up opportunities. | No. Children are already busy with many subjects. | I
Should the working week be reduced to four days? | Yes. Employees would get more time with their families. | No. In many sectors, a shorter week could reduce output and raise costs. | II
Should plastic bags be banned completely? | Yes. They pollute rivers and harm animals for many years. | No. Plastic bags are cheap and many people like them. | I
Should coaching classes be regulated by the government? | Yes. Some coaching centres charge high fees and make false claims about results. | No. All coaching classes are good. | I
Should there be an entrance test for admission to every college course? | Yes. Tests are used in many countries. | No. Many people dislike tests. | N
Should cars be banned in the old city centre? | Yes. This will reduce pollution and make the narrow streets safer for walkers. | No. Shops in the area depend on customers who come by car, and many could lose business. | B
Should the retirement age be raised to 65 years? | Yes. People live longer and many are fit to work at 60. | No. Young people would have fewer job openings. | B
Should students be allowed to grade their teachers? | Yes. It would give teachers useful feedback on their teaching. | No. Students are young. | I
Should internet access be provided free in all villages? | Yes. It would help villagers get information, education and government services. | No. Villagers do not need the internet. | I
Should junk food be banned in school canteens? | Yes. It harms children's health and encourages poor eating habits. | No. Children will eat junk food outside school anyway. | I
Should India host more international sports events? | Yes. It brings prestige and improves sports facilities. | No. Some events have cost far more than planned and left unused stadiums. | B
Should tax be reduced on books? | Yes. Cheaper books would encourage reading. | No. The government must raise money somehow. | I"""

# assertion | reason | code: TT1 (both true, R explains A), TT0 (both true, R does not explain A), TF, FT, FF
AR_OPTS = ["Both A and R are true, and R is the correct explanation of A", "Both A and R are true, but R is not the correct explanation of A", "A is true, but R is false", "A is false, but R is true", "Both A and R are false"]
AR_IDX = {"TT1": 0, "TT0": 1, "TF": 2, "FT": 3, "FF": 4}
AR = """We feel colder on a windy day than on a still day at the same temperature. | Moving air carries heat away from the body faster. | TT1
Ice floats on water. | Ice is denser than water. | TF
The sun rises in the east. | The earth rotates from west to east. | TT1
Iron rusts in damp air. | Rusting needs both oxygen and moisture. | TT1
Plants make their own food. | Plants need sunlight for photosynthesis. | TT1
Mumbai has a humid climate. | Mumbai is a hill station. | TF
The moon shines at night. | The moon produces its own light. | TF
Sound cannot travel through a vacuum. | Sound needs a medium such as air or water to travel. | TT1
Deserts are very hot during the day and cold at night. | Sand heats up and cools down quickly. | TT1
The Ganga is the longest river in Maharashtra. | The Ganga rises in the Himalayas. | FT
Lightning is seen before thunder is heard. | Light travels much faster than sound. | TT1
Cactus plants have thick, fleshy stems. | Cactus plants grow in many gardens. | TT0
Salt is added to icy roads in cold countries. | Salt lowers the freezing point of water. | TT1
Copper is used in electric wires. | Copper is a good conductor of electricity. | TT1
The earth has seasons. | The earth is the largest planet in the solar system. | TF
India has a federal system of government. | India has both a central government and state governments. | TT1
Penguins can fly long distances. | Penguins are birds. | FT
Diamonds are used for cutting glass. | Diamond is the hardest natural substance. | TT1"""

# probably true/false: passage | list of (inference, code) code in DT, PT, DI, PF, DF
PTF_OPTS = ["Definitely true", "Probably true", "Data inadequate", "Probably false", "Definitely false"]
PTF_IDX = {"DT": 0, "PT": 1, "DI": 2, "PF": 3, "DF": 4}
PTF = [
("""India's services sector now contributes more than half of the country's economic output, while agriculture contributes less than a fifth. Yet agriculture still employs about two-fifths of the workforce. As a result, income per worker in farming is much lower than in services. Economists argue that moving workers out of low-productivity farming into manufacturing and services is key to raising incomes, but manufacturing has grown more slowly than hoped and has not absorbed as many workers as expected.""",
 [("Agriculture employs more workers than its share of output would suggest.", "DT"), ("Manufacturing has created as many jobs as economists expected.", "DF"), ("Many farm workers would earn more if they found jobs in services.", "PT"), ("Most of India's exports come from agriculture.", "DI"), ("Income per worker in services is lower than in farming.", "DF")]),
("""A survey of 2,000 working professionals in five Indian cities found that average commute times had risen by twenty per cent over five years. Bengaluru reported the longest average commute, while Pune showed the sharpest increase. Most respondents said they would accept a slightly lower salary in exchange for the option to work from home two days a week. Companies, however, have been calling employees back to offices in larger numbers since last year.""",
 [("Commuting has become more time-consuming for professionals in these cities.", "DT"), ("Some employees who are called back to office would prefer hybrid work.", "PT"), ("Pune has the longest commute of the five cities.", "PF"), ("The survey covered professionals in rural areas.", "DF"), ("Bengaluru has more professionals than any other Indian city.", "DI")]),
("""The state government launched a scheme last year to give bicycles to girls who enrol in class nine. In the districts where the scheme was implemented first, enrolment of girls in class nine rose by fifteen per cent, while it rose by three per cent in other districts. Teachers report that girls who live more than five kilometres from school have benefited the most. The scheme will be extended to all districts next year.""",
 [("Distance to school was a barrier to education for some girls.", "PT"), ("Enrolment of girls in class nine fell in districts without the scheme.", "DF"), ("The scheme is already running in every district of the state.", "DF"), ("The scheme also improved the girls' exam results.", "DI"), ("Enrolment of girls rose faster where the scheme was implemented first.", "DT")]),
("""Sales of two-wheelers in rural areas grew strongly this festive season, after two years of weak demand. Dealers attribute the rise to a good monsoon, which raised farm incomes, and to easier loan offers from finance companies. Sales of cars in rural areas also grew, though at a slower rate than two-wheelers. Some analysts caution that a part of the demand may be pent-up purchases that had been postponed earlier.""",
 [("Farm incomes were higher this year than in the previous two years.", "PT"), ("Two-wheeler demand in rural areas had been weak in recent years.", "DT"), ("Rural car sales grew faster than two-wheeler sales.", "DF"), ("The growth in two-wheeler sales will continue at the same pace next year.", "DI"), ("Finance companies stopped offering loans this festive season.", "DF")]),
]

# critical reasoning: stem (argument + question) | correct | 4 wrong
CR = """A study found that people who drink green tea daily have lower rates of heart disease. The author concludes that green tea protects against heart disease. Which of the following, if true, most weakens the conclusion? | Green tea drinkers in the study also exercised more and smoked less than others. | Green tea is popular in many Asian countries. | Some people dislike the taste of green tea. | Green tea contains less caffeine than coffee. | Heart disease is a leading cause of death worldwide.
The city installed brighter street lights in one area, and reported crime in that area fell by 30 per cent the next year. The city council concludes that brighter lights reduce crime. Which of the following, if true, most strengthens the conclusion? | In similar areas without new lights, reported crime did not fall during the same period. | The new lights use less electricity than the old ones. | Some residents complained the lights were too bright. | Crime is higher in summer than in winter. | The lights were installed by a private contractor.
A company's sales rose after it hired a famous actor to advertise its shampoo. The marketing head argues that the actor's advertisements caused the rise. Which of the following is an assumption in the argument? | No other major factor, such as a price cut, caused the rise in sales during the period. | The actor uses the shampoo himself. | Shampoo sales always rise in the summer. | Famous actors charge high fees. | Competitors also used famous actors.
Students who attend coaching classes score higher in entrance exams than those who do not. Therefore, coaching classes improve exam scores. Which of the following, if true, most weakens this argument? | Students who join coaching classes are, on average, already better prepared and more motivated before joining. | Coaching classes are expensive. | Many coaching classes are located in big cities. | Entrance exams are held once a year. | Some students prefer to study alone.
To reduce the number of road accidents, the government should raise the minimum age for a driving licence from 18 to 21. Which of the following, if true, most supports this proposal? | Drivers aged 18 to 21 are involved in a much higher share of accidents than older drivers. | Many people learn to drive after the age of 25. | Most cars on the road are less than ten years old. | Driving tests are conducted by the transport office. | Accidents are more common on highways than in cities.
Online classes save travel time for students. So, all college classes should be held online. Which of the following, if true, most weakens the argument? | Many students learn better through face-to-face discussion and laboratory work that cannot be done online. | Online platforms are easy to use. | Many students own smartphones. | Travel to college can be tiring. | Some teachers are good at using technology.
A restaurant reduced its prices by 10 per cent, and its total revenue increased. The owner concludes that customers in the area are very sensitive to price. Which of the following, if true, most strengthens the owner's conclusion? | The number of customers rose by much more than 10 per cent after the price cut. | The restaurant also changed its menu. | Other restaurants in the area raised their prices. | The restaurant's costs went up during the period. | The price cut was advertised only on social media.
The number of people visiting public libraries in the city has fallen by half over ten years. Hence, people in the city are reading less than before. Which of the following, if true, most weakens the argument? | Sales of e-books and use of online reading apps in the city have grown sharply over the same period. | Libraries in the city have reduced their opening hours. | Many libraries are in old buildings. | Some libraries charge a small membership fee. | The city's population has grown slightly.
Factory X switched to a four-day working week, and its output per worker rose. The manager says other factories should do the same to raise productivity. Which of the following is an assumption on which the manager's recommendation depends? | Conditions in other factories are similar enough for the same change to have a similar effect. | Factory X is the largest factory in the region. | Workers prefer a five-day week. | Output per worker cannot be measured accurately. | Four-day weeks are common in other countries.
A city found that areas with more trees had fewer cases of heat-related illness. The city plans to plant trees across the city to reduce such illness. Which of the following, if true, most supports the plan? | Trees lower local temperatures by providing shade and releasing moisture into the air. | Trees take several years to grow fully. | Some residents are allergic to pollen. | The city has many parks already. | Planting trees is cheaper than building roads.
'Our toothpaste is recommended by more dentists than any other brand,' claims an advertisement. Which of the following, if true, most weakens the claim's value? | The company surveyed only dentists who had received free samples from it. | The toothpaste is available in two flavours. | Dentists recommend brushing twice a day. | The toothpaste is more expensive than others. | The advertisement was shown on television.
Since the new highway opened, businesses in the town along the old road have lost customers. The town council argues that the highway caused the decline. Which of the following, if true, most strengthens the council's argument? | Most of the lost customers were travellers who used to pass through the town on the old road. | The town's population has been stable. | The highway was built ahead of schedule. | The town has a famous temple. | Businesses in other towns are doing well.
Employees who take more holidays are rated higher by their managers. So, the company should encourage employees to take more holidays. Which of the following is an assumption in the argument? | Taking holidays leads to better performance, rather than better performers simply taking more holidays. | Managers like employees who take holidays. | The company has enough staff. | Holidays are expensive. | Employees do not like their work.
Mobile phone use while driving has increased, and so have road accidents. Therefore, phone use is the main cause of the rise in accidents. Which of the following, if true, most weakens the argument? | The number of vehicles on the road has doubled during the same period. | Most phones now have a driving mode. | Phones are cheaper than before. | Many drivers use phones for navigation. | Accidents are reported more often on television.
A survey shows that people who own pets report being happier. A pet food company concludes that owning a pet makes people happier. Which of the following questions would be most useful in evaluating the conclusion? | Were people who chose to own pets already happier before getting them? | How many pets does an average owner have? | What brand of pet food do owners buy? | How old are most pets? | Do pet owners live in cities or villages?
The government plans to cut the tax on fuel to reduce inflation. Which of the following, if true, most supports the plan? | Fuel costs make up a large part of transport costs, which affect the prices of most goods. | Fuel is imported from many countries. | Many people own two-wheelers. | Fuel prices change every day. | Tax revenue is used to build roads.
A shop owner noticed that sales rose on days when soft music was played in the shop. She concludes that music makes customers buy more. Which of the following, if true, most weakens her conclusion? | Music was played mainly on weekends and holidays, when the shop is usually busier anyway. | The music was played at a low volume. | Customers said they liked the music. | The shop sells clothes and shoes. | Music systems are not expensive.
The town's new swimming pool has been crowded every day since it opened. So the town should build a second pool. Which of the following is an assumption in this argument? | The demand for swimming will remain high and not fall after the novelty wears off. | Swimming is good for health. | The first pool was built cheaply. | Other towns have more than one pool. | Swimming lessons are available at the pool.
Since the introduction of a fine for littering, the streets of the city have become cleaner. Therefore, fines are the best way to keep streets clean. Which of the following, if true, most weakens the argument? | At the same time, the city doubled the number of street cleaners and dustbins. | The fine is collected by the municipal corporation. | Many citizens support the fine. | Some streets are cleaner than others. | The fine was introduced in the summer.
People who read the news daily know more about current affairs. So reading the news daily would help MBA aspirants in group discussions. Which of the following, if true, most strengthens the argument? | Group discussion topics are frequently based on current affairs. | Many newspapers are available online. | Group discussions last about fifteen minutes. | Some aspirants dislike reading newspapers. | MBA courses are two years long."""


def selection(b, n):
    """Computed selection-criteria sets: eligibility rules with exceptions, applied to candidates."""
    rng = b.rng
    OPT = ["The candidate is to be selected", "The candidate is not to be selected", "The case is to be referred to the General Manager", "The case is to be referred to the Director", "The data provided are not adequate to take a decision"]
    made = 0
    ref = dt.date(2026, 12, 1)
    while made < n:
        age_lo, age_hi = 21, 30
        grad_pct = rng.choice([55, 60])
        exp_years = rng.choice([2, 3])
        test_pct = rng.choice([45, 50])
        interview_pct = rng.choice([40, 50])
        rules = (f"<p>A company wants to recruit management trainees. A candidate must:</p><ol>"
                 f"<li>be at least {age_lo} and not more than {age_hi} years old as on 1 December 2026;</li>"
                 f"<li>be a graduate with at least {grad_pct}% marks;</li>"
                 f"<li>have at least {exp_years} years of work experience after graduation;</li>"
                 f"<li>have secured at least {test_pct}% marks in the selection test;</li>"
                 f"<li>have secured at least {interview_pct}% marks in the interview.</li></ol>"
                 f"<p>However, if a candidate satisfies all the conditions except:</p><ol type='a'>"
                 f"<li>(2), but is a postgraduate with at least {grad_pct + 5}% marks, the case is to be referred to the General Manager;</li>"
                 f"<li>(3), but has at least one year of experience and secured at least {test_pct + 15}% marks in the selection test, the case is to be referred to the Director.</li></ol>"
                 f"<p>In each question below, details of one candidate are given. You have to decide on the basis of the conditions given and the information provided. You are not to assume anything other than the information provided. All candidates are graduates.</p>")
        pid = b.passage("lr-sel", rules, title="Read the conditions carefully and answer the questions that follow.")
        k = 0
        want = [0, 1, 2, 3, 4]
        rng.shuffle(want)
        tries = 0
        while k < 5 and tries < 400:
            tries += 1
            target = want[k]
            name = rng.choice(NAMES) + " " + rng.choice(["Patil", "Shah", "Rao", "Iyer", "Joshi", "Kulkarni", "Desai", "Mehta", "Naik", "Pawar"])
            age = rng.randint(19, 33)
            born = dt.date(2026 - age, rng.randint(1, 12), rng.randint(1, 28))
            age_exact = ref.year - born.year - ((ref.month, ref.day) < (born.month, born.day))
            g = rng.choice([grad_pct - 7, grad_pct - 3, grad_pct, grad_pct + 4, grad_pct + 12])
            pg = rng.random() < 0.4
            pgp = rng.choice([grad_pct + 3, grad_pct + 6, grad_pct + 10]) if pg else None
            ex = rng.choice([0.5, 1, 1.5, exp_years, exp_years + 1, exp_years + 3])
            t = rng.choice([test_pct - 5, test_pct, test_pct + 8, test_pct + 15, test_pct + 20])
            iv = rng.choice([interview_pct - 5, interview_pct, interview_pct + 10])
            missing = rng.random() < 0.25
            miss = rng.choice(["test", "interview", "exp"]) if missing else None
            c = {1: age_lo <= age_exact <= age_hi, 2: g >= grad_pct, 3: ex >= exp_years, 4: t >= test_pct, 5: iv >= interview_pct}
            known = {1: True, 2: True, 3: miss != "exp", 4: miss != "test", 5: miss != "interview"}
            def decide(ex_, t_, iv_):
                ok = {1: age_lo <= age_exact <= age_hi, 2: g >= grad_pct, 3: ex_ >= exp_years, 4: t_ >= test_pct, 5: iv_ >= interview_pct}
                if not (ok[1] and ok[4] and ok[5]):
                    return 1
                if ok[2] and ok[3]:
                    return 0
                if not ok[2] and ok[3]:
                    return 2 if (pg and pgp >= grad_pct + 5) else 1
                if ok[2] and not ok[3]:
                    return 3 if (ex_ >= 1 and t_ >= test_pct + 15) else 1
                return 1
            exs = [0.5, 1.5, exp_years, exp_years + 2] if miss == "exp" else [ex]
            ts = [test_pct - 10, test_pct, test_pct + 20] if miss == "test" else [t]
            ivs = [interview_pct - 10, interview_pct + 10] if miss == "interview" else [iv]
            outs = {decide(a1, a2, a3) for a1 in exs for a2 in ts for a3 in ivs}
            res = outs.pop() if len(outs) == 1 else 4
            if res != target:
                continue
            parts = [f"{name} was born on {born.strftime('%d %B %Y').lstrip('0')}.", f"{'He' if False else 'The candidate'} graduated with {g}% marks{f' and completed a postgraduate degree with {pgp}% marks' if pg else ''}."]
            if miss != "exp":
                parts.append(f"The candidate has been working for {('one year' if ex == 1 else f'{ex:g} years')} since graduation.")
            if miss != "test":
                parts.append(f"The candidate scored {t}% in the selection test.")
            if miss != "interview":
                parts.append(f"The candidate scored {iv}% in the interview.")
            k += 1
            b.add("lr-sel", p(" ".join(parts)), res, OPT, keep_order=True, passage=pid, seq=k, difficulty=3)
        if k == 5:
            made += 1


def build(seed=101):
    b = Bank("lr_verbal", seed)
    def lines(s):
        return [[c.strip() for c in l.split("|")] for l in s.strip().splitlines()]
    for st, i, ii, a in lines(SC):
        b.add("lr-sc", p("Read the statement and the two conclusions. Decide which conclusion(s) definitely follow(s) from the statement.", f"<b>Statement:</b> {esc(st)}", f"<b>Conclusions:</b><br>I. {esc(i)}<br>II. {esc(ii)}"), IDX[a], five("c"), keep_order=True)
    for st, i, ii, a in lines(SA):
        b.add("lr-sa", p("Read the statement and the two assumptions. An assumption is something taken for granted. Decide which assumption(s) is/are implicit in the statement.", f"<b>Statement:</b> {esc(st)}", f"<b>Assumptions:</b><br>I. {esc(i)}<br>II. {esc(ii)}"), IDX[a], five("a"), keep_order=True)
    for st, i, ii, a in lines(COA):
        b.add("lr-coa", p("Read the statement and the two suggested courses of action. A course of action follows if it is practical and helps solve or reduce the problem.", f"<b>Statement:</b> {esc(st)}", f"<b>Courses of action:</b><br>I. {esc(i)}<br>II. {esc(ii)}"), IDX[a], five("x"), keep_order=True)
    for i, ii, a in lines(CE):
        b.add("lr-ce", p("Read the two statements below and decide how they are related.", f"I. {esc(i)}<br>II. {esc(ii)}"), CE_IDX[a], CE_OPTS, keep_order=True)
    for q, i, ii, a in lines(ARG):
        b.add("lr-arg", p("Decide which of the arguments is a 'strong' argument. A strong argument is important and directly related to the question; a weak one is minor or not directly related.", f"<b>Question:</b> {esc(q)}", f"<b>Arguments:</b><br>I. {esc(i)}<br>II. {esc(ii)}"), IDX[a], five("g"), keep_order=True)
    for a_, r_, code in lines(AR):
        b.add("lr-ar", p(f"<b>Assertion (A):</b> {esc(a_)}", f"<b>Reason (R):</b> {esc(r_)}"), AR_IDX[code], AR_OPTS, keep_order=True)
    for text, infs in PTF:
        pid = b.passage("lr-ptf", p(esc(text)) + p("Examine each inference separately in the context of the passage and decide its degree of truth or falsity."), title="Read the passage and judge each inference that follows.")
        for k, (inf, code) in enumerate(infs):
            b.add("lr-ptf", p(f"<b>Inference:</b> {esc(inf)}"), PTF_IDX[code], PTF_OPTS, keep_order=True, passage=pid, seq=k + 1)
    for stem, right, *wrong in lines(CR):
        b.add("lr-cr", p(esc(stem)), esc(right), [esc(w) for w in wrong], difficulty=3)
    selection(b, 14)
    b.save()


if __name__ == "__main__":
    build()
