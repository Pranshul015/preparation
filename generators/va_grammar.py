"""Grammar: spot the error, and sentence improvement. Written for this bank."""
from common import Bank, p, esc

# Four parts | ... || index of the wrong part (1-4), or 5 for no error.
SPOT = """Neither the manager nor his assistants | was present | at the meeting | held yesterday. || 2
Each of the students | have submitted | the assignment | before the deadline. || 2
The committee has | taken their | decision after | a long discussion. || 2
She is one of those women | who has | worked hard | all their lives. || 2
I have been living | in Pune | since five years | and I love it. || 3
He did not know | where was | the station | in that unfamiliar town. || 2
The news | are | very encouraging | for the investors. || 2
Mathematics | is | my favourite | subjects. || 4
If I was you, | I would | accept the offer | without delay. || 1
He is senior | than me | by three years | in the office. || 2
The furniture | in this room | are | very old. || 3
Hardly had he reached | the station | than the train | left. || 3
No sooner did the bell ring | when the students | rushed out | of the class. || 2
One should do | his duty | sincerely | at all times. || 2
The police has | arrested | the thief | who stole the car. || 1
He prefers tea | than coffee | in the morning | and evening. || 2
Despite of | the heavy rain, | the match | was completed. || 1
She has returned | from London | last week | with her family. || 1
The book which | you gave me | is very interesting | to read. || 5
Ten kilometres | are | a long distance | to walk. || 2
Bread and butter | are | my usual | breakfast. || 2
He asked me | that why | I was late | for the class. || 2
I am looking forward | to meet you | at the conference | next month. || 2
The teacher, along with | her students, | were going | on a picnic. || 3
Unless you do not work hard, | you will not | pass | the examination. || 1
The scenery | of Kashmir | are | beautiful. || 3
We discussed about | the problem | for hours | but found no solution. || 1
She is | more cleverer | than her | elder sister. || 2
I will call you | after I will reach | home | tonight. || 2
Many a student | have | passed | this test. || 2
The cattle | is grazing | in the | field. || 2
He has not | completed | his work | yet. || 5
Scarcely had I | left home | when it | started raining. || 5
The jury | were divided | in their | opinions. || 5
Every boy and girl | were given | a gift | at the party. || 2
He insisted to go | to the market | despite | the storm. || 1
Please return back | the book | to the library | by Monday. || 1
Either you | or he | are responsible | for this loss. || 3
The quality of | these mangoes | are | not good. || 3
My friend and guide | have | come | to meet me. || 2
I have seen | him | yesterday | in the market. || 1
She sings | very good | at every | function. || 2
He was angry | on me | for coming | late. || 2
The number of | accidents | are increasing | every year. || 3
A number of | students | was absent | today. || 3
Let you and I | go | to the cinema | tonight. || 1
The poor | is | often | neglected. || 2
I wish I | was | a bird | flying in the sky. || 2
He gave me | an advice | that changed | my life. || 2
The doctor advised him | to give up | smoking | at once. || 5
Mumbai is | bigger than | any city | in Maharashtra. || 3
She cut | a sorry figure | before | her friends. || 5
He is | the most tallest | boy | in the class. || 2
I don't know | how to swim | and so | does my brother. || 3
Whom do you think | is | the best candidate | for the job? || 1
Besides being | a doctor, | he is | a writer also. || 5
The house is | built | of bricks | and stones. || 5
Though he worked hard | but he | could not | succeed. || 2
It is high time | we leave | for | the airport. || 2
I am used | to work | late | at night. || 2
The children | was playing | in the | park. || 2
She don't | like | spicy | food. || 1
They have | been married | since | twenty years. || 4
He is good | in | mathematics | and science. || 2
I have bought | three dozens | of eggs | from the shop. || 2
He denied | to have | taken | the money. || 2
The boy | who's bag | was stolen | complained to the teacher. || 2
I object | to be | treated | like this. || 2
The sum and substance | of his speech | were | clear to everyone. || 3
He told | that he | would come | tomorrow. || 1
The lion | is | a king | of the jungle. || 3
She is fond | about | reading | novels. || 2
Your's | sincerely, | Ravi | Kumar. || 1
We should | always | obey to | our parents. || 3
The train | had already left | when | we reached the station. || 5
I have | lesser | money | than you. || 2
The work | has been | completed | yesterday. || 2"""

# sentence | bold part | correct replacement | wrong 1 | wrong 2 | wrong 3   (5th option is always "No improvement")
IMPROVE = """He is | <b>junior than me</b> in service. | junior to me | junior from me | more junior than me | junior with me
The meeting | <b>was put off to</b> next week because the chairman was ill. | was postponed to | was put on to | was put off for | was put in to
She | <b>did not went</b> to school yesterday. | did not go | had not went | does not went | not went
I | <b>am knowing</b> him for ten years. | have known | knew | was knowing | had been know
If he | <b>would have worked</b> harder, he would have passed. | had worked | worked | would work | has worked
The manager | <b>is having</b> two cars. | has | have | is had | having
I prefer walking | <b>than driving</b> on Sundays. | to driving | over driving | than to drive | then driving
He | <b>has went</b> home early today. | has gone | have gone | has go | had went
Not only she sings | <b>but also she dances</b> well. | she also dances | and also dances | but dances also | but she also dancing
The reason for his absence | <b>is because</b> he was ill. | is that | is due to | was because | being that
She made him | <b>to clean</b> the room. | clean | cleaning | cleaned | for cleaning
We | <b>have reached</b> the station before the train arrived. | had reached | reached already | are reaching | have been reached
I | <b>would rather to stay</b> at home tonight. | would rather stay | would rather staying | would rather stayed | would rather be stay
He is so honest | <b>that he will never tell</b> a lie. | No improvement | that he never will telling | so he will never tell | that never he will tell
Hardly | <b>he had entered</b> the room when the lights went out. | had he entered | did he entered | he entered | has he entered
The workers | <b>demanded for</b> higher wages. | demanded | demanded about | demanded to | demand of
He | <b>returned back</b> the money he had borrowed. | returned | return back | returned again | was returning back
Each of the players | <b>were given</b> a medal. | was given | were giving | have given | are given
She was | <b>too much tired</b> to walk any further. | too tired | very much tired | so much tired | tired too much
The criminal | <b>was hanged</b> at dawn. | No improvement | was hung | had hung | hanged
I look forward | <b>to hear</b> from you soon. | to hearing | for hearing | for hear | hearing
They | <b>discussed about</b> the plan for an hour. | discussed | discussed on | discussed over | had discussed about
He has | <b>less friends</b> than his brother. | fewer friends | lesser friends | few friends | little friends
Unless you | <b>don't apologise</b>, I will not speak to you. | apologise | not apologise | do apologise not | will apologise
The furniture | <b>were</b> arranged neatly. | was | have been | are | being
She has been working here | <b>since three months</b>. | for three months | from three months | before three months | in three months
No sooner had he left | <b>than</b> it began to rain. | No improvement | when | then | before
He is one of the best players | <b>that has ever played</b> for India. | that have ever played | who has ever played | that ever played | which has ever played
Neither of the two answers | <b>are correct</b>. | is correct | were correct | have been correct | being correct
We must | <b>cope up with</b> the new rules. | cope with | cope up | cope against | cope on"""


def build(seed=71):
    b = Bank("va_grammar", seed)
    rng = b.rng
    for line in SPOT.strip().splitlines():
        parts, idx = line.split("||")
        parts = [x.strip() for x in parts.split("|")]
        idx = int(idx) - 1
        assert len(parts) == 4, line
        options = [f"({chr(65 + i)}) {esc(t)}" for i, t in enumerate(parts)] + ["(E) No error"]
        stem = p("Read the sentence to find out whether there is any grammatical error in it. The error, if any, will be in one part of the sentence. If there is no error, choose 'No error'.",
                 "<b>" + " / ".join(f"{esc(t)} ({chr(65 + i)})" for i, t in enumerate(parts)) + "</b>")
        b.add("va-gram", stem, idx, options, keep_order=True)
    for line in IMPROVE.strip().splitlines():
        cols = [c.strip() for c in line.split("|")]
        pre, bold, right, *wrong = cols
        if right == "No improvement":
            answer = "No improvement"
            opts = wrong[:3]
            if len(opts) < 3:
                opts = wrong + ["No change needed"]
        else:
            answer = right
            opts = wrong[:3]
        stem = p("Which of the following phrases should replace the phrase in bold to make the sentence grammatically correct? If the sentence is correct as it is, choose 'No improvement'.",
                 f"{pre} {bold}")
        choices = [answer] + opts if answer != "No improvement" else opts + []
        if answer == "No improvement":
            fixed = opts[:4]
            while len(fixed) < 4:
                fixed.append(bold.replace("<b>", "").split("</b>")[0] + " itself")
            rng.shuffle(fixed)
            b.add("va-gram", stem, 4, fixed[:4] + ["No improvement"], keep_order=True)
        else:
            b.add("va-gram", stem, answer, opts, fifth="No improvement")
    b.save()


if __name__ == "__main__":
    build()
