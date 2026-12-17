"""Vocabulary: synonyms, antonyms, idioms, spellings, one-word substitutions. Word lists written for this bank."""
from common import Bank, p

# word : synonym : antonym
WORDS = """abate:diminish:intensify
abundant:plentiful:scarce
accelerate:hasten:retard
acquit:exonerate:convict
adamant:unyielding:flexible
adversity:misfortune:prosperity
affluent:wealthy:destitute
alleviate:relieve:aggravate
ambiguous:equivocal:explicit
amiable:friendly:hostile
ample:sufficient:meagre
animosity:hostility:goodwill
apathy:indifference:enthusiasm
arduous:strenuous:effortless
arrogant:haughty:humble
astute:shrewd:naive
audacious:daring:timid
austere:severe:lavish
authentic:genuine:counterfeit
benevolent:kind:malevolent
bewilder:confuse:enlighten
bizarre:strange:ordinary
blunt:frank:tactful
brittle:fragile:sturdy
candid:frank:evasive
capricious:fickle:steady
cautious:careful:reckless
cease:stop:continue
coherent:logical:incoherent
commence:begin:conclude
compassion:sympathy:cruelty
conceal:hide:reveal
concise:brief:verbose
condemn:denounce:praise
conspicuous:noticeable:inconspicuous
contempt:scorn:respect
copious:abundant:sparse
covert:secret:overt
credible:believable:implausible
cryptic:obscure:clear
curtail:reduce:extend
dainty:delicate:coarse
dearth:scarcity:abundance
deceit:fraud:honesty
defer:postpone:expedite
deplete:exhaust:replenish
diligent:industrious:lazy
discord:conflict:harmony
dismal:gloomy:cheerful
docile:obedient:unruly
dormant:inactive:active
eminent:distinguished:obscure
endorse:support:oppose
enigma:mystery:certainty
ephemeral:transient:permanent
eradicate:eliminate:establish
erratic:irregular:consistent
exemplary:ideal:deplorable
exorbitant:excessive:reasonable
expedite:hasten:delay
fallacy:misconception:truth
feeble:weak:strong
ferocious:fierce:gentle
fervent:passionate:apathetic
flourish:thrive:wither
frugal:thrifty:extravagant
futile:useless:effective
gregarious:sociable:reclusive
grotesque:distorted:graceful
hamper:hinder:facilitate
haughty:proud:modest
hostile:antagonistic:friendly
humane:compassionate:cruel
hypocrisy:insincerity:sincerity
immaculate:spotless:dirty
impartial:unbiased:prejudiced
impede:obstruct:assist
imminent:impending:distant
impetuous:rash:cautious
incessant:constant:intermittent
indigenous:native:foreign
indolent:idle:energetic
inevitable:unavoidable:avoidable
infamous:notorious:reputable
inhibit:restrain:encourage
innate:inborn:acquired
insolent:rude:courteous
jovial:cheerful:morose
judicious:wise:foolish
lament:mourn:rejoice
lavish:extravagant:sparing
lethargic:sluggish:energetic
lucid:clear:obscure
magnanimous:generous:petty
malicious:spiteful:benevolent
meagre:scanty:ample
meticulous:careful:careless
mitigate:lessen:worsen
mundane:ordinary:extraordinary
negligent:careless:attentive
nimble:agile:clumsy
novice:beginner:expert
obedient:compliant:defiant
obsolete:outdated:modern
obstinate:stubborn:docile
ominous:threatening:auspicious
opaque:cloudy:transparent
opulent:luxurious:impoverished
ostentatious:showy:modest
pacify:calm:provoke
paucity:scarcity:abundance
perpetual:everlasting:temporary
pertinent:relevant:irrelevant
placid:calm:turbulent
plausible:believable:improbable
pragmatic:practical:idealistic
precarious:unstable:secure
prevalent:widespread:rare
pristine:untouched:polluted
proficient:skilled:inept
profound:deep:superficial
prolific:productive:barren
prudent:sensible:rash
punctual:prompt:late
quell:suppress:incite
rebuke:reprimand:praise
reluctant:unwilling:eager
remote:distant:near
replenish:refill:drain
resilient:tough:fragile
reticent:reserved:talkative
robust:strong:weak
sagacious:wise:foolish
scrutinise:examine:overlook
serene:tranquil:agitated
shrewd:astute:gullible
sluggish:slow:brisk
solemn:serious:frivolous
spurious:fake:genuine
stagnant:still:flowing
steadfast:loyal:wavering
sturdy:strong:flimsy
subtle:delicate:obvious
succinct:concise:wordy
superfluous:unnecessary:essential
tangible:concrete:intangible
tedious:boring:exciting
tenacious:persistent:irresolute
timid:shy:bold
tranquil:peaceful:noisy
trivial:insignificant:important
turbulent:stormy:calm
unanimous:united:divided
vague:unclear:definite
valiant:brave:cowardly
venerate:revere:despise
vigilant:watchful:careless
vindicate:justify:accuse
volatile:unstable:stable
vulnerable:exposed:protected
wary:cautious:trusting
zealous:eager:indifferent
zenith:peak:nadir"""

IDIOMS = """to beat about the bush|to avoid coming to the main point
to burn the midnight oil|to work or study late into the night
a blessing in disguise|something good that first seemed bad
to break the ice|to make people feel comfortable at the start
to call it a day|to stop working on something
to cry over spilt milk|to regret something that cannot be undone
to hit the nail on the head|to describe exactly what is causing a problem
to let the cat out of the bag|to reveal a secret by mistake
once in a blue moon|very rarely
to pull someone's leg|to tease or joke with someone
to see eye to eye|to agree fully with someone
to turn a deaf ear|to refuse to listen
to bite off more than one can chew|to take on more than one can handle
to cut corners|to do something cheaply or carelessly
to get cold feet|to become nervous and back out
to go the extra mile|to make more effort than expected
in hot water|in trouble
to keep one's fingers crossed|to hope for a good outcome
to make ends meet|to manage with the money one has
to miss the boat|to lose an opportunity
on cloud nine|extremely happy
to spill the beans|to disclose secret information
to take with a pinch of salt|to not believe something completely
under the weather|feeling unwell
to add fuel to the fire|to make a bad situation worse
a piece of cake|something very easy
to be all ears|to listen eagerly
to bury the hatchet|to make peace
to face the music|to accept the consequences of one's actions
the ball is in your court|it is your turn to decide or act
a hot potato|a controversial issue
to steal the show|to attract the most attention
to throw in the towel|to admit defeat
to have a chip on one's shoulder|to carry a grievance
to smell a rat|to suspect something is wrong
a white elephant|a costly possession that is of little use
to be at loggerheads|to be in strong disagreement
to read between the lines|to understand the hidden meaning
to leave no stone unturned|to try every possible means
to nip in the bud|to stop something at an early stage
to rest on one's laurels|to stop trying after early success
a red-letter day|a very important or happy day
to show the white feather|to show cowardice
to sit on the fence|to avoid taking sides
to be in the same boat|to face the same difficult situation
to put the cart before the horse|to do things in the wrong order
to blow one's own trumpet|to boast about oneself
to keep the wolf from the door|to avoid starvation or poverty
to wash one's dirty linen in public|to discuss private matters openly
a storm in a teacup|a lot of fuss about a small matter"""

ONEWORD = """a person who loves books|bibliophile
a person who cannot be corrected|incorrigible
one who knows everything|omniscient
a government by the people|democracy
a speech made without preparation|extempore
a person who does not believe in God|atheist
that which cannot be read|illegible
that which cannot be seen|invisible
a person who walks in sleep|somnambulist
fear of heights|acrophobia
a place where bees are kept|apiary
a list of items to be discussed at a meeting|agenda
one who looks on the bright side|optimist
one who looks on the dark side|pessimist
a person who eats too much|glutton
a story in which animals speak|fable
killing of one's own brother|fratricide
a person who is new to a profession|novice
a word that means the opposite of another|antonym
the study of birds|ornithology
the study of the human mind|psychology
a person who hates mankind|misanthrope
a cure for all diseases|panacea
that which is easily broken|fragile
one who is present everywhere|omnipresent
an animal that eats only plants|herbivore
a written account of one's own life|autobiography
a person who leaves his country to live elsewhere|emigrant
the practice of having one spouse|monogamy
a place where orphans live|orphanage
that which cannot be avoided|inevitable
a person who is very careful about small details|meticulous
a sudden and violent rise of the people against the government|rebellion
an office with high pay but little work|sinecure
one who is unable to pay debts|insolvent
words written on a tomb|epitaph
a medicine that counters a poison|antidote
a period of ten years|decade
a person who speaks many languages|polyglot
a handwriting that cannot be read|illegible"""

SPELL = ["accommodate", "achievement", "acquaintance", "conscientious", "embarrass", "entrepreneur", "guarantee", "harass", "independent", "liaison",
         "maintenance", "millennium", "necessary", "occasionally", "occurrence", "perseverance", "privilege", "questionnaire", "recommend", "rhythm",
         "separate", "threshold", "unnecessary", "vacuum", "withhold", "bureaucracy", "connoisseur", "definitely", "exaggerate", "fluorescent",
         "government", "hierarchy", "jeopardise", "knowledgeable", "manoeuvre", "noticeable", "parliament", "receive", "supersede", "tomorrow",
         "committee", "convenience", "deterrent", "discipline", "fulfil", "humorous", "irresistible", "lightning", "mischievous", "omission"]


CLUSTERS = [c.split(",") for c in """careful,cautious,wary,prudent,meticulous,vigilant,watchful,attentive
wise,shrewd,astute,sagacious,judicious,sensible
calm,serene,tranquil,placid,peaceful,still
strong,robust,sturdy,tough,resilient
clear,lucid,explicit,definite,coherent,logical
brief,concise,succinct
stop,cease,conclude
frank,candid,blunt
hasten,expedite,accelerate,prompt,brisk
abundant,plentiful,copious,ample,sufficient,abundance
scarcity,dearth,paucity,scarce,meagre,scanty,sparse,sparing
friendly,amiable,sociable,gregarious,courteous,goodwill
hostile,antagonistic,hostility,animosity,conflict,discord
proud,haughty,arrogant,insolent,rude
cheerful,jovial
lazy,idle,indolent,lethargic,sluggish,slow,inactive,dormant
weak,feeble,fragile,brittle,flimsy,delicate,dainty
generous,magnanimous,kind,benevolent,humane,compassionate,compassion,sympathy
cruel,malicious,malevolent,spiteful,cruelty
obscure,cryptic,vague,unclear,ambiguous,equivocal,cloudy,opaque,enigma,mystery
fake,spurious,counterfeit,fraud,deceit
genuine,authentic,honesty,sincerity
modest,humble
showy,ostentatious,lavish,extravagant,opulent,luxurious,wealthy,affluent
rash,reckless,impetuous
stubborn,obstinate,adamant,unyielding,tenacious,persistent,steadfast,loyal
boring,tedious,mundane,ordinary
hinder,impede,obstruct,hamper,inhibit,restrain,suppress,quell
reduce,curtail,diminish,abate,lessen,mitigate,alleviate,relieve
secret,covert,hide,conceal
permanent,perpetual,everlasting,constant,incessant
temporary,transient,ephemeral
notorious,infamous
timid,shy,reserved,reticent
brave,valiant,daring,audacious,bold
useless,futile
unwilling,reluctant
eager,zealous,enthusiastic,passionate,fervent,enthusiasm
indifference,apathy,apathetic,indifferent
obedient,docile,compliant
practical,pragmatic
believable,credible,plausible
unstable,volatile,precarious,erratic,irregular
native,indigenous
inborn,innate
praise,endorse,support
denounce,condemn,rebuke,reprimand,scorn,contempt
mourn,lament
revere,venerate,respect
distant,remote
deep,profound
skilled,proficient,expert
beginner,novice
productive,prolific,thrive,flourish
stormy,turbulent,agitated
useful,effective
outdated,obsolete
strange,bizarre,grotesque,distorted
exhaust,deplete,drain
refill,replenish
eliminate,eradicate
postpone,defer,delay,retard
begin,commence
justify,vindicate,exonerate,acquit
threatening,ominous
impending,imminent
intensify,aggravate,worsen,provoke,incite
destitute,impoverished,barren
reveal,enlighten,overt,obvious,conspicuous,noticeable,transparent
continue,extend
careless,negligent,dirty
foolish,naive,gullible,trusting
noisy,talkative,verbose,wordy
important,essential,relevant
active,energetic,brisk,steady
encourage,facilitate,assist
hostile,unruly,defiant
gentle,docile,obedient
superficial,trivial,insignificant
genuine,authentic""".splitlines()]


def related(a, b):
    a, b = a.lower(), b.lower()
    return a == b or any(a in c and b in c for c in CLUSTERS)


def misspell(rng, w):
    outs = set()
    tries = 0
    while len(outs) < 4 and tries < 200:
        tries += 1
        s = list(w)
        r = rng.random()
        i = rng.randrange(1, len(s) - 1)
        if r < 0.3 and s[i] == s[i + 1 if i + 1 < len(s) else i]:
            del s[i]  # drop a double letter
        elif r < 0.5:
            s.insert(i, s[i])  # double a letter
        elif r < 0.7 and i + 1 < len(s):
            s[i], s[i + 1] = s[i + 1], s[i]
        elif r < 0.85:
            swaps = {"a": "e", "e": "a", "i": "e", "o": "a", "u": "o", "c": "s", "s": "c"}
            if s[i] in swaps:
                s[i] = swaps[s[i]]
        else:
            if "ie" in w:
                s = list(w.replace("ie", "ei", 1))
            elif "ei" in w:
                s = list(w.replace("ei", "ie", 1))
        c = "".join(s)
        if c != w:
            outs.add(c)
    return list(outs)


def build(seed=61):
    b = Bank("va_vocab", seed)
    rng = b.rng
    rows = [l.split(":") for l in WORDS.strip().splitlines()]
    syns = [r[1] for r in rows]
    ants = [r[2] for r in rows]
    def pick(pool, avoid, k):
        out = []
        for x in rng.sample(pool, len(pool)):
            if any(related(x, y) for y in avoid) or x in out:
                continue
            out.append(x)
            if len(out) == k:
                break
        return out
    for w, s, a in rows:
        wr = pick(syns + ants, [w, s, a], 3) + [a]
        b.add("va-voc", p(f"Choose the word most nearly <b>similar</b> in meaning to <b>{w.upper()}</b>."), s, wr)
        wr = pick(ants + syns, [w, s, a], 3) + [s]
        b.add("va-voc", p(f"Choose the word most nearly <b>opposite</b> in meaning to <b>{w.upper()}</b>."), a, wr)
    idi = [l.split("|") for l in IDIOMS.strip().splitlines()]
    for ph, mean in idi:
        others = [m for _, m in idi if m != mean]
        b.add("va-voc", p(f"Choose the option that best expresses the meaning of the idiom: <b><i>{ph}</i></b>"), mean, rng.sample(others, 4))
    one = [l.split("|") for l in ONEWORD.strip().splitlines()]
    for desc, word in one:
        others = list(dict.fromkeys(w for _, w in one if w != word))
        b.add("va-voc", p(f"Choose the one word that can be substituted for: <b>{desc}</b>"), word, rng.sample(others, 4))
    for w in SPELL:
        wr = misspell(rng, w)
        if len(wr) >= 4:
            b.add("va-voc", p("Choose the correctly spelt word."), w, wr)
    b.save()


if __name__ == "__main__":
    build()
