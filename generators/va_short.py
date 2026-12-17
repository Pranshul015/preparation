"""Fill in the blanks, jumbled sentences (para jumbles) and paragraph completion. Written for this bank."""
import itertools
from common import Bank, p, esc

# sentence with ___ (one or two blanks) | correct | four wrong options (for two blanks: "word1, word2")
FIB = """The government has decided to ___ the scheme until the new budget is approved. | suspend | suspense | suspension | suspended | suspending
Her ___ remarks offended almost everyone at the dinner. | tactless | tactful | tactical | tact | tactile
The scientist's theory was ___ by the results of the experiment. | vindicated | vindictive | vended | vacated | vanquished
Despite repeated warnings, he continued to ___ the safety rules. | flout | flaunt | float | flaunted | flounce
The company's profits have been ___ for three years, so the board is worried. | declining | declaring | deferring | defining | deluding
A good leader must be ___ to the needs of the team. | sensitive | sensible | sensual | sensory | senseless
The judge asked the witness to ___ on the details of the accident. | elaborate | eliminate | evaporate | elevate | evacuate
The minister's speech was so ___ that nobody could understand his position. | ambiguous | ambitious | ambient | amicable | ample
Water is ___ to all forms of life. | essential | essence | essentially | essay | estimated
The old bridge was declared unsafe and was ___ last month. | demolished | demoted | demanded | denoted | deported
She is too ___ to admit that she was wrong. | proud | pride | prided | proudly | prudent
The festival ___ thousands of tourists to the city every year. | attracts | attacks | attaches | attends | attains
We must ___ the use of plastic if we want cleaner rivers. | curb | curve | curd | curl | cure
He was ___ for his bravery during the flood rescue. | honoured | honest | honoured not | honouring | honourable
The doctor ___ rest for at least two weeks. | prescribed | proscribed | described | subscribed | inscribed
The ___ of the drought was felt across the entire state. | impact | impart | impound | impair | impel
After the long debate, the motion was ___ by a narrow margin. | defeated | deflated | defected | deflected | deferred
The firm hopes to ___ its losses by cutting costs. | recoup | recount | recline | recede | recruit
The children listened ___ as the old man told his story. | intently | intentionally | intensely | internally | intensively
The new law is meant to ___ consumers from fraud. | protect | project | protest | prospect | protract
He tried to ___ his guilt by blaming his colleagues. | conceal | concede | conceive | concern | conclude
The results were so ___ that the team decided to repeat the study. | inconsistent | incompetent | incessant | inconsequent | incandescent
Good communication can ___ many misunderstandings in the workplace. | prevent | present | pretend | prevail | preserve
The ___ of the new metro line will reduce traffic on the main road. | construction | constitution | consumption | contraction | conscription
Her argument was ___ and backed by solid data. | cogent | codgent | cognate | contingent | cohesive
The temple is ___ for its intricate stone carvings. | renowned | renounced | rented | reformed | rendered
Farmers are ___ on the monsoon for a good harvest. | dependent | defendant | descendant | decadent | despondent
The committee will ___ the proposal before making a decision. | scrutinise | scrupulous | scramble | scribble | scorch
The speaker's ___ voice kept the audience awake. | animated | annotated | annexed | annulled | antiquated
His ___ attitude towards work cost him the promotion. | casual | causal | casualty | causally | causative
The ___ between the two neighbours was finally resolved in court. | dispute | dispose | dispense | disrupt | disport
The novel gives a ___ picture of village life in the 1950s. | vivid | livid | rigid | timid | valid
Exercise helps to ___ stress and improve sleep. | reduce | induce | deduce | seduce | produce
The army was called in to ___ order after the riots. | restore | restrain | restrict | resort | resound
The ___ of the river during the monsoon flooded several villages. | swelling | swelter | sweeping | swerving | sweltering
She has an ___ talent for music that her teachers noticed early. | innate | inmate | inane | inert | inapt
Unemployment remains a ___ problem in many developing countries. | persistent | pertinent | persuasive | perishable | permissive
The officer refused to ___ to the demands of the protesters. | yield | wield | shield | field | yelled
The manager praised the team for its ___ effort during the audit. | collective | collected | collector | collecting | colloquial
The ___ of the report must be kept confidential until Monday. | contents | contexts | contests | contracts | contacts
The meeting was ___ because the chairman fell ill. | ___ | ___ | ___ | ___ | ___
The ___ of fuel prices has hit transport companies hard. | escalation | escalator | escapade | escort | eschewing
The two countries signed a treaty to ___ trade barriers. | dismantle | dismiss | dismount | dismay | dishonour
India's ___ diversity is reflected in its many languages and festivals. | cultural | cultivated | culinary | culpable | cultured not
She ___ her success to the support of her parents. | attributes | attracts | attends | attaches | attempts
The athlete's ___ performance earned her a place in the national team. | consistent | consisting | constituent | consistently | consent
Rising sea levels ___ a serious threat to coastal cities. | pose | posit | poise | propose | posture
The ___ of the evidence led the court to drop the case. | paucity | parity | probity | pomposity | perversity
The teacher tried to ___ curiosity in her students. | kindle | kennel | kindly | kidnap | knuckle
The professor's lectures were ___, covering the subject in great depth. | exhaustive | exhausted | exhausting | exhaling | exotic
The ___ was so heavy that we could hardly see the road. ___ the ___ | fog | frog | fob | fug | foe
Her ___ to detail makes her an excellent editor. | attention | intention | retention | contention | tension
The new policy aims to ___ small businesses with cheap loans. | bolster | bluster | blister | boulder | bolder
Although the plan was ___, it failed because of poor execution. | sound | sounding | soundly | sounded | soundless
The ___ in the hall fell silent when the results were announced. | audience | audition | audit | auditor | audacity
The village is ___ by hills on three sides. | surrounded | surrendered | surmounted | surpassed | surveyed
The ___ of his speech was that hard work always pays. | gist | gust | gash | gasp | jest
The project was ___ due to lack of funds. | abandoned | abundant | abounded | abased | abated not
Many species are on the ___ of extinction. | verge | verse | verb | vergence | vague
The minister ___ the allegations as baseless. | dismissed | dismayed | discussed | disposed | distended"""

FIB2 = """The new manager was ___ about the changes, but the staff were ___ to accept them. | enthusiastic, reluctant | reluctant, eager | indifferent, keen | anxious, happy | eager, willing
Although the task seemed ___ at first, she completed it with ___ ease. | daunting, remarkable | easy, great | simple, little | difficult, no | trivial, surprising
The report was ___ because it ___ several important facts. | misleading, omitted | accurate, included | brief, mentioned | detailed, stated | reliable, ignored
His ___ nature made him popular, while his brother's ___ manner kept people away. | genial, aloof | gloomy, cheerful | shy, friendly | rude, polite | quiet, warm
The rains were ___ this year, so the reservoirs are ___. | scanty, empty | heavy, empty | scanty, overflowing | normal, dry | late, full
The evidence against him was ___, yet the jury found him ___. | overwhelming, innocent | weak, guilty | strong, guilty | doubtful, innocent | clear, responsible
Instead of ___ the problem, the committee chose to ___ it for another year. | solving, postpone | creating, solve | ignoring, discuss | finding, hide | avoiding, settle
The city's population is ___, and its roads are ___ crowded. | growing, increasingly | shrinking, more | stable, less | falling, very | rising, rarely"""

# five sentences in the correct order
PJ = """Every year, thousands of students move to Pune for higher education.|This steady flow has changed the character of several neighbourhoods.|Areas near the colleges are now full of hostels, cafes and coaching centres.|Rents in these areas have risen faster than in the rest of the city.|As a result, many older residents have moved to quieter suburbs.
The first step in solving any problem is to define it clearly.|A vague problem leads to vague solutions that rarely work.|Once the problem is defined, the causes can be listed and examined.|Only then should possible solutions be compared.|The best solution is the one that removes the main cause at a reasonable cost.
Honeybees communicate through a remarkable dance.|When a bee finds a rich source of nectar, it returns to the hive.|There it performs a waggle dance in front of the other bees.|The angle of the dance shows the direction of the flowers relative to the sun.|The length of the waggle tells the others how far away the flowers are.
Mobile banking has spread rapidly in rural India.|Earlier, villagers often had to travel long distances to reach a bank branch.|Now they can send and receive money from their phones in seconds.|This has made it easier for families to receive money from relatives working in cities.|However, low awareness of online fraud remains a serious concern.
The monsoon is the lifeline of Indian agriculture.|Nearly half of the country's farmland depends on rain rather than irrigation.|A delayed or weak monsoon therefore hurts crop output directly.|Lower output pushes up food prices across the country.|This is why economists track the monsoon as closely as farmers do.
Reading regularly improves more than just vocabulary.|It trains the mind to stay focused on one task for a long time.|This ability is becoming rare in an age of constant notifications.|Students who read for pleasure often find it easier to study for exams.|So a daily reading habit is one of the best investments a student can make.
The company launched its first electric scooter in 2019.|Sales were slow at first because buyers worried about charging.|To solve this, the company set up charging points at petrol pumps.|Within two years, sales had tripled.|The company now plans to export scooters to Southeast Asia.
Sleep is often the first thing people sacrifice when they are busy.|Yet research shows that lack of sleep harms memory and judgement.|Tired people also make more mistakes at work and on the road.|Over time, poor sleep is linked to heart disease and diabetes.|Getting enough rest is therefore not a luxury but a necessity.
Traffic jams cost Indian cities billions of rupees every year.|The obvious answer seems to be building more roads.|But new roads often fill up with even more vehicles within a few years.|Experts call this effect induced demand.|They argue that better public transport is a more lasting solution.
The ancient city of Hampi was once the capital of the Vijayanagara Empire.|At its peak in the sixteenth century, it was one of the richest cities in the world.|Foreign travellers wrote with wonder about its markets and temples.|In 1565 the empire was defeated and the city was plundered.|Today its ruins are a UNESCO World Heritage Site visited by thousands.
A budget is simply a plan for how money will be spent.|Many people avoid making one because it seems restrictive.|In fact, a budget gives freedom by showing where money actually goes.|With that knowledge, wasteful spending can be cut without much pain.|The money saved can then go towards goals that really matter.
Plastic waste has become one of the biggest threats to marine life.|Every year, millions of tonnes of plastic enter the oceans.|Turtles and seabirds often mistake plastic bags for food.|Swallowing plastic can block their digestive systems and kill them.|Cutting single-use plastic is therefore an urgent priority.
Interviews are stressful for most candidates.|Much of this stress comes from not knowing what to expect.|Practising common questions with a friend can reduce this uncertainty.|It also helps candidates notice nervous habits they were unaware of.|Well-prepared candidates usually appear calmer and more confident.
Tea was introduced to large-scale cultivation in India by the British.|They wanted to break China's monopoly over the tea trade.|Assam was found to have native tea plants growing in the wild.|Plantations were set up there in the 1830s.|Within decades, India had become one of the world's largest tea producers.
Online shopping has changed how people buy everyday goods.|Customers can compare prices across many sellers in minutes.|This has forced shops to offer better deals to stay competitive.|Small retailers, however, often cannot match these discounts.|Many of them have now started selling online themselves.
A good presentation begins long before the speaker reaches the stage.|It begins with understanding who the audience is.|The speaker can then choose examples that the audience will relate to.|Slides should support the message, not repeat every word.|Finally, rehearsal turns a good plan into a smooth delivery.
The village had no electricity until 2015.|That year, a solar micro-grid was installed with help from a local NGO.|For the first time, children could study after sunset.|Small shops began to stay open in the evening, raising their income.|The success led neighbouring villages to ask for similar grids.
Inflation means that prices rise over time.|When prices rise, each rupee buys fewer goods than before.|People who keep all their savings in cash therefore become poorer every year.|To protect themselves, many invest in assets that grow faster than prices.|Understanding inflation is thus the first lesson in personal finance.
Some animals survive the winter by hibernating.|During hibernation, their body temperature falls sharply.|Their heartbeat and breathing also slow down.|This allows them to use very little energy for months.|They live on fat stored during the summer and autumn.
Group discussions are a common part of MBA selection.|Panels use them to see how candidates think and interact.|Speaking first can help, but only if the point made is sensible.|Listening to others and building on their ideas is equally valued.|Candidates who dominate without listening often score poorly.
The printing press was invented in Europe in the fifteenth century.|Before that, books had to be copied by hand.|Hand copying was slow, so books were rare and expensive.|The press made it possible to produce hundreds of copies quickly.|As books became cheaper, literacy spread across the continent.
Water scarcity is no longer a problem only of deserts.|Many fast-growing cities now face severe shortages in summer.|Groundwater is being pumped out faster than rain can refill it.|Lakes that once supplied water have been built over.|Rainwater harvesting is one simple way cities can respond.
The startup began in a small garage with two founders.|Their first product, a budgeting app, attracted few users.|They noticed that users mostly liked one small feature, the bill reminder.|So they rebuilt the app around that feature alone.|Within a year the new app had a million downloads.
Volcanoes are often seen only as agents of destruction.|However, volcanic ash produces some of the most fertile soils on earth.|This is why farming communities settle on the slopes of active volcanoes.|They accept the risk in exchange for rich harvests.|Modern monitoring helps them get warning before major eruptions.
Most people believe that multitasking saves time.|Studies suggest the opposite is true.|The brain does not really do two tasks at once; it switches between them.|Each switch costs a little time and attention.|Over a day, these small losses add up to a large drop in productivity.
Cricket came to India with British sailors and soldiers.|At first it was played mainly by the British in cantonments.|The Parsi community of Bombay was among the first Indian groups to take it up.|By the early twentieth century, Indian teams were touring England.|Today India is the financial centre of world cricket.
Fixed deposits are popular among cautious savers.|They offer a guaranteed rate of interest for a fixed period.|The money, however, cannot usually be withdrawn early without a penalty.|Also, the interest earned is fully taxable for most people.|So savers should compare the post-tax return with other options.
A forest fire can spread with frightening speed.|Dry leaves and grass act as fuel that catches fire easily.|Strong winds carry burning embers far ahead of the main fire.|These embers start new fires in places firefighters have not reached.|This is why fire lines are cleared well before the dry season.
Many great inventions were discovered by accident.|Penicillin is perhaps the most famous example.|Alexander Fleming noticed that mould had killed bacteria in a dish he had left out.|He realised the mould produced a substance that could fight infection.|That accidental observation went on to save millions of lives.
A city's footpaths say a lot about its priorities.|In many Indian cities, footpaths are broken, narrow or occupied by vendors.|Pedestrians are then forced to walk on the road beside fast traffic.|This makes walking both unpleasant and dangerous.|Better footpaths would encourage more people to walk short distances."""

# paragraph with a missing last sentence | correct | four wrong
PC = """Many companies now allow employees to work from home for part of the week. Employees save hours of commuting, and companies save on office space. However, some managers worry that teamwork and new ideas suffer when people rarely meet. ___ | The challenge, therefore, is to find a balance that keeps both the savings and the collaboration. | Therefore, all offices should be closed permanently. | Commuting in large cities has become much easier in recent years. | Managers are usually against all forms of change. | Office space has become cheaper than ever before.
Indian farmers often sell their crops immediately after harvest, when prices are lowest. They do this because they need cash to repay loans and buy inputs for the next season. If they had access to proper storage and short-term credit, ___ | they could wait and sell when prices recover. | they would stop farming altogether. | prices would fall even further at harvest time. | loans would no longer be needed by anyone. | they would sell their land to traders.
A healthy diet is not only about eating less. It is also about eating the right mix of foods. Fruits, vegetables, whole grains and proteins each provide different nutrients that the body needs. ___ | Cutting out entire food groups can therefore do more harm than good. | Fruits are more expensive than vegetables in most cities. | Eating less is the only way to stay healthy. | Proteins are found only in meat. | Most people do not like vegetables.
The city introduced a congestion charge for cars entering the busiest central area during peak hours. Within six months, traffic in the zone fell by a fifth and bus journeys became faster. Shopkeepers had feared a loss of customers, ___ | but sales in the area actually rose as more people came by bus and on foot. | so the charge was doubled immediately. | and buses were removed from the area. | because cars are the only way to reach shops. | and the city decided to build more parking.
Coral reefs cover less than one per cent of the ocean floor. Yet they support about a quarter of all marine species. Rising sea temperatures cause corals to expel the algae that feed them, a process called bleaching. ___ | If high temperatures persist, the bleached corals die, and the life they support disappears with them. | Coral reefs are found only in cold waters. | Bleaching is a technique used to clean coral for jewellery. | Most marine species live on land. | Algae are harmful to all forms of life.
Learning a new language as an adult is often thought to be very difficult. Children seem to pick up languages effortlessly. However, adults have advantages too: they can understand grammar rules and use study techniques deliberately. ___ | With consistent practice, adults can therefore become quite fluent. | Children should therefore never learn languages. | Grammar rules are useless for learning a language. | Most adults speak only one language. | Language learning ends at the age of twelve.
The new highway cut the travel time between the two cities from six hours to three. Trucks could now deliver goods faster, and businesses along the route expanded. But villages bypassed by the highway lost the roadside trade that had sustained them. ___ | Thus, the same road brought prosperity to some and hardship to others. | The highway was closed soon after it was built. | Trucks are banned on most highways in India. | Villages generally prefer to be far from trade. | Travel times between cities have increased everywhere.
Some people believe that talent alone decides success. Studies of top performers, however, show that most of them practised deliberately for thousands of hours. They sought feedback, focused on weaknesses and kept raising their targets. ___ | Talent may give a head start, but sustained practice decides how far one goes. | Feedback is harmful to top performers. | Top performers never practise. | Talent is easy to measure in childhood. | Success depends only on luck.
Online reviews strongly influence what people buy. A product with hundreds of positive reviews feels safer than one with none. Unfortunately, some sellers pay for fake reviews to boost their ratings. ___ | Buyers should therefore read reviews critically rather than trust the star rating alone. | All online reviews are fake. | Products with no reviews are always better. | Sellers are not allowed to sell online. | Reviews have no effect on sales.
The Western Ghats receive heavy rainfall during the monsoon. Their forests act like a sponge, soaking up water and releasing it slowly into rivers. When these forests are cut, ___ | rainwater rushes off the slopes, causing floods in the monsoon and dry rivers in summer. | rainfall in the region doubles. | rivers flow evenly through the year. | the monsoon stops reaching India. | the soil becomes more fertile.
A study found that students who explained concepts to their classmates remembered them better than those who only reread their notes. Explaining forces the learner to organise ideas and spot gaps in understanding. ___ | Teaching others is therefore one of the most effective ways to learn. | Rereading notes is the best way to remember. | Classmates usually dislike explanations. | Students should avoid talking during study. | Understanding has no link with memory.
Small savings, made regularly, can grow into a large sum over time. This is because interest is earned not only on the original amount but also on the interest already added. ___ | Starting to save early, even in small amounts, therefore makes a big difference. | Interest is never added to savings. | Saving is useful only for rich people. | Large savings cannot be built from small amounts. | Banks pay interest only once a year on the original sum.
Museums used to be places where objects were kept behind glass with short labels. Visitors walked past quietly and left. Today many museums use interactive displays, audio guides and workshops. ___ | As a result, they attract more young visitors than before. | Museums have therefore stopped displaying objects. | Audio guides are banned in most museums. | Young people do not visit museums at all. | Workshops are held only in schools.
In many offices, meetings take up a large part of the working week. Often, they have no clear agenda and end without decisions. Employees then have to stay late to finish their actual work. ___ | Keeping meetings short and focused could save time for everyone. | Meetings should be made longer to cover more topics. | Employees prefer to stay late every day. | Agendas make meetings unnecessary. | Decisions should never be taken in meetings.
Electric vehicles produce no exhaust fumes on the road. However, the electricity that charges them often comes from coal-fired power plants. ___ | So their real environmental benefit depends on how clean the power supply is. | So electric vehicles cause more pollution than any other vehicle. | Coal-fired plants produce no pollution. | Therefore, petrol cars are always cleaner. | Electricity is not needed to run electric vehicles.
The Indian Railways carries more than twenty million passengers a day. For many families, it is the only affordable way to travel long distances. Any rise in fares therefore ___ | affects the budgets of millions of ordinary people. | has no impact on passengers. | is welcomed by all travellers. | reduces the number of trains to zero. | makes air travel cheaper.
Handwritten notes are slower to make than typed ones. But this slowness can be an advantage. Because students cannot write down every word, they must listen, summarise and choose what matters. ___ | This deeper processing often leads to better understanding and recall. | Typed notes are illegal in many colleges. | Students should stop taking notes. | Listening is not needed to write notes. | Summarising makes notes harder to understand.
Tigers in India were once hunted close to extinction. Strict laws, protected reserves and community programmes helped their numbers recover. Recent surveys show the population has more than doubled in two decades. ___ | Yet loss of habitat outside reserves remains a threat to this success. | Tigers are therefore no longer found in India. | Hunting tigers is now encouraged. | Protected reserves have been closed. | Community programmes reduced tiger numbers.
Many people make New Year resolutions with great enthusiasm. By February, most of them have given up. One reason is that the goals are too vague, such as 'get fit' or 'read more'. ___ | Specific, measurable goals are far more likely to be kept. | Vague goals are the easiest to achieve. | People should never make resolutions. | February is the best month to start new habits. | Enthusiasm always lasts the whole year.
The town's only cinema hall closed in 2010 as people switched to watching films at home. Last year, a group of young residents reopened it as a community space. It now hosts film screenings, plays and workshops. ___ | The once-empty building has become the busiest place in town on weekends. | Nobody in the town is interested in films. | The building was demolished soon after. | Plays are not allowed in community spaces. | People stopped watching films altogether."""


def perms_options(rng, n=5):
    letters = "ABCDE"
    correct_order = list(range(n))
    rng.shuffle(correct_order)
    return correct_order


def build(seed=81):
    b = Bank("va_short", seed)
    rng = b.rng
    for line in FIB.strip().splitlines():
        cols = [c.strip() for c in line.split("|")]
        if "___" in cols[1] or len(cols) != 6 or cols[0].count("___") != 1:
            continue
        s, a, *w = cols
        w = [x for x in w if " not" not in x]
        if len(w) < 4:
            continue
        b.add("va-fib", p("Choose the word that best fills the blank.", esc(s).replace("___", "_______")), a, w)
    for line in FIB2.strip().splitlines():
        s, a, *w = [c.strip() for c in line.split("|")]
        b.add("va-fib", p("Choose the pair of words that best fills the blanks.", esc(s).replace("___", "_______")), a, w, difficulty=3)
    for line in PJ.strip().splitlines():
        sents = [x.strip() for x in line.split("|")]
        assert len(sents) == 5, line
        order = list(range(5))
        rng.shuffle(order)  # order[k] = index of the true sentence shown as letter k
        letters = "ABCDE"
        shown = "<br>".join(f"<b>{letters[k]}.</b> {esc(sents[order[k]])}" for k in range(5))
        pos = {order[k]: letters[k] for k in range(5)}
        correct = "".join(pos[i] for i in range(5))
        wrong = set()
        while len(wrong) < 4:
            x = list(correct)
            i, j = rng.sample(range(5), 2)
            x[i], x[j] = x[j], x[i]
            if rng.random() < 0.4:
                i, j = rng.sample(range(5), 2)
                x[i], x[j] = x[j], x[i]
            c = "".join(x)
            if c != correct:
                wrong.add(c)
        b.add("va-pj", p("The sentences below, when arranged properly, form a coherent paragraph. Choose the most logical order.", shown), correct, list(wrong))
    for line in PC.strip().splitlines():
        para, a, *w = [c.strip() for c in line.split("|")]
        b.add("va-pc", p("Choose the option that best completes the paragraph.", esc(para).replace("___", "_______")), esc(a), [esc(x) for x in w])
    b.save()


if __name__ == "__main__":
    build()
