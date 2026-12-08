#!/usr/bin/env python3
"""27 首古诗英译数据。保持 id 一致。
每首: (英文标题, 英文作者, 英文朝代, [英文诗句], [(词,释义)], 英文白话译文, 英文赏析)
"""
import json

POEMS_EN = {
'jingyesi': ("Quiet Night Thoughts", "Li Bai", "Tang", [
    "Moonlight shines before my bed,",
    "I wonder if it is frost upon the ground.",
    "I raise my head to gaze at the bright moon,",
    "Then lower it, thinking of my hometown.",
], [("wonder", "to suppose or guess"), ("raise", "to lift up"), ("hometown", "the place where one's family lives")],
    "Bright moonlight falls before the bed, like a layer of white frost on the ground. I look up at the bright moon, then look down and think of my faraway home.",
    "Li Bai lived alone in a strange city. At night, seeing the moon, he thought of his home. He compared moonlight to frost — white, bright, and a little cool. The two little actions, raising and lowering his head, show his longing perfectly. Just twenty words, yet everyone knows it by heart. It is the most famous poem in all of Tang poetry."),

'yonge': ("Singing of the Goose", "Luo Binwang", "Tang", [
    "Goose, goose, goose,",
    "It bends its neck and sings to the sky.",
    "White feathers float on green water,",
    "Red feet paddle the clear ripples.",
], [("bend", "to curve"), ("sing", "here, the goose's cry"), ("paddle", "to move through water with the feet")],
    "Goose, goose, goose! It bends its neck and sings to the sky. White feathers float on the green water, and red feet paddle the clear ripples.",
    "Luo Binwang wrote this poem when he was only seven! The little poet saw a white goose in a pond and was fascinated. The poem is full of color — white feathers, green water, red feet, clear waves — and full of sound, too, with the cry of 'goose, goose, goose.' The picture is so bright and lively, the great goose seems alive on the page."),

'chunxiao': ("Spring Dawn", "Meng Haoran", "Tang", [
    "Sleeping in spring, I wake not till dawn;",
    "Everywhere I hear the birds singing.",
    "All night I heard the wind and rain;",
    "How many flowers have fallen, who can tell?",
], [("dawn", "daybreak"), ("hear", "to listen to a sound"), ("fall", "to drop down")],
    "In spring I sleep so soundly that dawn comes before I know it, and everywhere I hear birds singing. Remembering the wind and rain last night, I wonder how many flowers have been knocked down.",
    "Waking on a spring morning, the poet first hears the birds, then thinks of last night's wind and rain, and worries that the flowers have fallen. He does not describe the spring scene directly. Instead he writes what he hears and thinks after waking, so we feel the beauty of spring and a gentle love for the flowers."),

'hua': ("A Painting", "Wang Wei", "Tang", [
    "Viewed from afar, the hills have color;",
    "Approached, the water makes no sound.",
    "Though spring is gone, the flowers remain;",
    "Though people come, the birds do not fly off.",
], [("color", "red, blue, green, and so on"), ("remain", "to stay")],
    "From far away, the hills show their color; come close, and the flowing water has no sound. Spring has passed, yet the flowers are still blooming; people approach, yet the birds do not fly away in fear.",
    "This poem is like a riddle, and the answer is 'a painting.' Real hills have color and real water has sound, but in a painting the hills have color while the water is silent. Real flowers wither and birds fly off, but in a painting the flowers never fade and the birds never leave. In four short lines, Wang Wei captures exactly what makes a painting a painting — clever indeed."),

'minnong2': ("Sympathy for the Farmers, No. 2", "Li Shen", "Tang", [
    "They hoe the fields at high noon,",
    "Sweat dripping into the soil beneath the grain.",
    "Who knows that the food upon our plates,",
    "Every single grain, is born of hard labor?",
], [("hoe", "to dig and loosen the soil"), ("every single", "each one"), ("hard labor", "very hard work")],
    "The farmers work in the fields under the blazing noon sun, and their sweat drips into the soil beneath the young plants. Who knows that the rice in our bowls, every single grain, comes from such hard work?",
    "This poem tells us how hard it is to grow food. The farmers toil beneath the scorching sun, their sweat falling into the earth, and only then does the rice in our bowls appear. So we must treasure our food and never waste a single grain."),

'gulangyue': ("The Moon in Childhood", "Li Bai", "Tang", [
    "As a child I did not know the moon,",
    "I called it a plate of white jade.",
    "Then I thought it a mirror from the fairy realm,",
    "Flying high among the blue clouds.",
], [("jade", "a precious green or white stone"), ("fairy realm", "the magical home of immortals"), ("mirror", "a looking glass")],
    "When I was little I did not recognize the moon, so I called it a white jade plate. Then I wondered if it were a fairy's mirror, flying above the blue clouds.",
    "As a child, Li Bai imagined the moon as a plate of white jade or a fairy's mirror. What wonderful imagination! This poem shows the innocence of a child's mind. After reading it, you might ask yourself: what did you think the moon was when you were small?"),

'cunju': ("Life in the Village", "Gao Ding", "Qing", [
    "In February, grass grows and orioles fly;",
    "Willows brush the bank, drunk on spring mist.",
    "The children come home early from school,",
    "And hurry to fly their kites in the east wind.",
], [("oriole", "a small yellow songbird"), ("brush", "to touch lightly while passing"), ("kite", "a toy that flies in the wind")],
    "In the second month, grass grows and orioles fly; willow branches gently brush the riverbank, as if drunk on the spring mist. The children return early from school and hasten to fly their paper kites in the east wind.",
    "This poem shows the joy of children flying kites in spring. The first two lines paint the scene — green grass, orioles, and willows; the last two show the children — out early from school, flying kites. As you read, you can almost see the kites dancing in the sky and the children running below."),

'xiaochi': ("The Little Pond", "Yang Wanli", "Song", [
    "The spring mouth flows silently, sparing its tiny stream;",
    "The tree shade loves the soft, clear water.",
    "The little lotus just shows its pointed tip,",
    "When already a dragonfly stands on top.",
], [("spare", "to be careful with, not waste"), ("shade", "shadow from the sun"), ("dragonfly", "a small insect with long wings")],
    "The spring trickles out quietly, as if reluctant to spend its little stream; the tree's shade falls on the water, loving the soft, sunny scene. The tiny lotus has only just shown its pointed tip when a dragonfly is already standing on it.",
    "This poem describes a small pond in fine detail. The loveliest part is the last two lines: the lotus has barely appeared when a dragonfly alights upon it. The poet caught that one fleeting moment, and the picture is both adorable and full of life."),

'jiangnan': ("Jiangnan", "Yuefu Folk Song", "Han", [
    "In Jiangnan we may gather lotus roots,",
    "How lush the lotus leaves grow!",
    "The fish play among the lotus leaves.",
    "They play to the east of the leaves,",
    "They play to the west of the leaves,",
    "They play to the south of the leaves,",
    "They play to the north of the leaves.",
], [("lush", "growing thick and green"), ("play", "to frolic or frolic about")],
    "In Jiangnan it is again the season for gathering lotus, and the lotus leaves grow so lush. The fish dart and play among the leaves — now to the east, now to the west, now to the south, now to the north.",
    "What makes this poem special is its repetition. Four directions describe the fish darting about, and it reads just like a song. As you read, you can almost see the little fish darting in and out beneath the leaves, so full of joy."),

'yongliu': ("Singing of the Willow", "He Zhizhang", "Tang", [
    "A tall willow, dressed in green jade,",
    "A thousand hanging boughs like green silk ribbons.",
    "Who has cut out these slender leaves?",
    "The spring wind of February is a pair of scissors.",
], [("bough", "a tree branch"), ("slender", "thin and graceful"), ("scissors", "a tool for cutting")],
    "The tall willow looks as if dressed in green jade, with thousands of hanging branches like green silk ribbons. Who has trimmed these delicate little leaves? Why, the spring wind of February is like a pair of scissors.",
    "The poet compares the willow to a dressed-up beauty, its branches to green ribbons, and finally the spring wind to a pair of scissors that 'cuts out' the fine leaves. That comparison is wonderful — it makes the invisible spring wind something you can almost see."),

'zengwanglun': ("To Wang Lun", "Li Bai", "Tang", [
    "I board a boat, about to depart,",
    "When suddenly I hear singing and footsteps on the shore.",
    "The Peach Blossom Pool may be a thousand feet deep,",
    "But not as deep as Wang Lun's love for me.",
], [("depart", "to leave"), ("shore", "the land beside water"), ("as deep as", "equally deep")],
    "I have just stepped onto the boat, about to leave, when suddenly I hear someone singing and stamping on the shore. However deep the Peach Blossom Pool may be, it cannot match the depth of Wang Lun's friendship for me.",
    "This is a poem Li Bai wrote to his good friend Wang Lun. The friend came to see him off, walking and singing as he went, and Li Bai was so moved that he said even the deepest pool could not match their friendship. The poem shows how precious a true friend's love can be."),

'wanglushan': ("Viewing the Waterfall at Mount Lu", "Li Bai", "Tang", [
    "Sunlight makes purple mist rise from the Incense Burner Peak;",
    "Far off, the waterfall hangs like a white ribbon before the cliffs.",
    "The rushing water falls straight down three thousand feet,",
    "I wonder if it is the Milky Way tumbling from the ninth heaven.",
], [("mist", "thin cloud or vapor"), ("cliff", "a steep rock face"), ("Milky Way", "the band of stars in the night sky")],
    "Sunlight falls on the Incense Burner Peak and purple mist rises. From far away, the waterfall seems to hang like a great white silk before the mountain. The water rushes straight down, as if three thousand feet long, and I cannot help wondering whether the Milky Way is falling from the highest heaven.",
    "Li Bai's imagination is boundless! He compares the waterfall to a white cloth hung before the mountain, and then to the Milky Way pouring down from the sky. 'Three thousand feet' is not literally true, but when you read it, the waterfall feels magnificent indeed."),

'shanxing': ("Walking in the Mountains", "Du Mu", "Tang", [
    "Far up the cold mountain, a stone path winds;",
    "Where white clouds rise, a few homes are seen.",
    "I stop my carriage, for I love this autumn dusk,",
    "When frost-touched leaves are redder than spring flowers.",
], [("wind", "to twist and turn"), ("dusk", "evening"), ("frost", "white ice crystals on cold mornings")],
    "Along a winding stone path I climb the mountain in late autumn; where white clouds rise, a few houses can dimly be seen. I stop my carriage because I love the maple woods at evening — the frost-touched leaves are redder than the flowers of spring.",
    "This poem paints an autumn mountain scene. The most famous line is the last: 'frost-touched leaves are redder than spring flowers.' Autumn often feels sad and bare, but in Du Mu's poem the maple leaves are brighter and redder than spring blossoms, making autumn feel more alive than spring."),

'zengliujingwen': ("To Liu Jingwen", "Su Shi", "Song", [
    "The lotus is gone, no more umbrella leaves to hold the rain;",
    "The chrysanthemum has faded, yet its branches brave the frost.",
    "Remember this: the finest scene of all the year,",
    "Is when the oranges are golden and the green tangerines.",
], [("brave", "to face without fear"), ("finest", "best"), ("tangerine", "a small orange-like fruit")],
    "The lotus flowers have withered, and even their umbrella-like leaves are gone; the chrysanthemums have faded, yet their branches still stand against the frost. The best scene of the whole year is the early winter, when the oranges turn golden and the tangerines are still green.",
    "Su Shi tells his friend: do not think winter has no beautiful scenery. Early winter, with golden oranges and green tangerines, is the best time of year. The poem encourages us to see the good in every season and every time of life, and to stay cheerful."),

'huixiang': ("A Homecoming, Written at Random", "He Zhizhang", "Tang", [
    "I left home young and return old;",
    "My accent unchanged, but my temples gray.",
    "The children see me and do not know me,",
    "They laugh and ask: Where did you come from, guest?",
], [("accent", "the way one's voice sounds when speaking"), ("temples", "the sides of the head near the ears"), ("guest", "a visitor")],
    "I left my home when young and return only in old age. My local accent has not changed, but my hair has turned gray and thin. The village children see me and do not recognize me; they laugh and ask, 'Where have you come from, honored guest?'",
    "He Zhizhang returned to his hometown in his eighties and was mistaken for a stranger by the village children. Ending with the children's innocent question makes the poem both funny and a little sad — he had been away so long. It captures the mixed feelings of every traveler coming home."),

'xiaohe': ("Leaving the Jingci Temple at Dawn, Seeing Off Lin Zifang", "Yang Wanli", "Song", [
    "After all, it is the West Lake in June,",
    "A scene unlike any other season.",
    "Lotus leaves stretch to the sky, an endless green;",
    "Lotus flowers in the sun, a red beyond compare.",
], [("endless", "with no end"), ("beyond compare", "more beautiful than anything else")],
    "Truly, this is the West Lake in the sixth month, its beauty unlike any other season. The lotus leaves stretch right to the horizon, an endless sea of green; the lotus flowers, lit by the sun, glow a specially brilliant red.",
    "This poem shows the lotus flowers of the West Lake in summer. 'Endless green leaves reaching the sky, lotus flowers red in the sun' — the contrast of green and red, the vast leaves and the sunlit blossoms, makes the colors dazzling. It is a famous line about lotuses for a thousand years."),

'jueju-huangli': ("Quatrain: Two Orioles Sing", "Du Fu", "Tang", [
    "Two golden orioles sing among the green willows,",
    "A line of white egrets rises into the blue sky.",
    "My window holds the snow of a thousand autumns on western peaks;",
    "My gate moors ships that have journeyed ten thousand miles to Wu.",
], [("egret", "a tall white water bird"), ("moor", "to tie up a boat"), ("journey", "a long trip")],
    "Two golden orioles sing in the green willow branches; a line of white egrets flies up into the blue sky. Through my window I see the snow that never melts on the western ridge, and at my gate are moored great ships bound for the distant land of Wu.",
    "Du Fu's poem is like four pictures — orioles near by, egrets far off, snowy mountains beyond the window, ships before the gate. There is sound and color, near and far. 'A thousand autumns' and 'ten thousand miles' stretch both time and space wide open."),

'minnong1': ("Sympathy for the Farmers, No. 1", "Li Shen", "Tang", [
    "In spring one seed is sown,",
    "In autumn ten thousand grains are reaped.",
    "Throughout the land no field lies fallow,",
    "Yet still the farmers starve.",
], [("sow", "to plant seeds"), ("reap", "to harvest"), ("fallow", "not planted, left empty")],
    "In spring a farmer plants a single seed; in autumn he harvests thousands of grains. No field in all the land lies idle, and yet the farmers still go hungry.",
    "This poem goes a step deeper than 'hoeing at noon.' The farmers work so hard and grow so much grain, yet they themselves cannot eat their fill. The poet speaks up for them, and teaches us to treasure food and care for those who toil so hard."),

'yeshusuo': ("Night Thoughts on the Road", "Ye Shaoweng", "Song", [
    "The wind rustles the plane-tree leaves, bringing cold;",
    "On the river, autumn wind stirs a traveler's longing.",
    "I know some children must be hunting crickets,",
    "For deep in the night, a lamp glows by the fence.",
], [("rustle", "to make a soft, dry sound"), ("longing", "missing someone far away"), ("fence", "a wall of wood or wire around a yard")],
    "The wind rustles through the plane-tree leaves, bringing a chill; on the river, the autumn wind awakens a traveler's homesickness. I know there must be children catching crickets, for late at night a lamp still shines beneath the fence.",
    "The poet is far from home, and the autumn wind makes him miss it deeply. Suddenly he sees a light beneath a distant fence and thinks of children hunting crickets. That warm little lamp softens the poem and brings a bit of comfort to his longing."),

'wangtianmen': ("Viewing Tianmen Mountain", "Li Bai", "Tang", [
    "Tianmen is split, the Chu River bursts through;",
    "Green water flows east, then swirls back here.",
    "Green mountains on both banks rise face to face,",
    "A lone sail comes from beside the sun.",
], [("split", "broken apart"), ("swirl", "to turn in a circle"), ("lone sail", "a single boat")],
    "Tianmen Mountain is split in two, and the Chu River rushes through the gap; the green water flows east and, reaching here, swirls around. The green hills on either bank rise up facing one another, and a lone sail drifts in from where the sun rises.",
    "Li Bai sailed down the river and looked at Tianmen Mountain. The mountain seemed 'split' by the river, the green hills seemed to 'walk' out to meet him, and a little boat came sailing from the sun. The whole poem is full of power and pictures, bringing the grand Yangtze River to life."),

'yinhu': ("Drinking on the Lake, First Sunny Then Rainy", "Su Shi", "Song", [
    "The water shimmers, lovely in the sun;",
    "The hills are hazy in rain — a different wonder.",
    "I would compare the West Lake to fair Xishi,",
    "Who looks lovely in light makeup or in rich.",
], [("shimmer", "to shine with flickering light"), ("hazy", "misty and unclear"), ("makeup", "paint and powder for the face")],
    "On a sunny day, the West Lake sparkles with shimmering light, lovely beyond words; in the rain, the hills are wrapped in mist, wonderfully strange as well. If I compare the West Lake to the beauty Xishi, then whether in light makeup or rich, she is charming.",
    "The cleverest part of this poem is comparing the West Lake to the beauty Xishi — whether in the 'rich makeup' of sunshine or the 'light makeup' of rain, the lake is beautiful. From then on, the West Lake has also been called the Lake of Xishi."),

'wangdongting': ("Viewing Dongting Lake", "Liu Yuxi", "Tang", [
    "Lake light and autumn moonlight blend in harmony;",
    "No wind stirs the surface, like an unpolished mirror.",
    "Far off I see the green of hill and lake —",
    "A silver plate holding a single green snail.",
], [("harmony", "a pleasant, balanced blend"), ("polish", "to rub until shiny"), ("snail", "a small creature with a spiral shell")],
    "The light of the lake and the glow of the autumn moon set each other off; with no wind, the surface is like a bronze mirror not yet polished. Seen from afar, the green hills and water of Dongting look like a single green snail resting on a silver plate.",
    "Liu Yuxi compares Dongting Lake to a silver plate and the little Junshan island in its center to a green snail upon it. The comparison is at once grand and delicate, gathering a vast expanse of lake and hills into one exquisite picture. What imagination!"),

'jueju-chiri': ("Quatrain: The Sun Is Late", "Du Fu", "Tang", [
    "The long spring sun makes hills and rivers fair;",
    "The spring breeze carries the scent of flowers and grass.",
    "The softened mud — swallows fly to and fro,",
    "The warm sand — mandarin ducks sleep.",
], [("scent", "a pleasant smell"), ("softened", "made soft and wet"), ("mandarin duck", "a colorful water bird, often seen in pairs")],
    "Under the lingering spring sun, the hills and rivers are beautiful; the spring breeze brings the fragrance of flowers and grass. The mud is soft and wet, and swallows fly about gathering it to build nests; the sand is warm, and mandarin ducks sleep peacefully.",
    "This poem captures the warmth of spring. The swallows flying are movement, the mandarin ducks sleeping are stillness — one active, one quiet — and together they show both the comfort and the life of spring. In twenty words you can almost smell the flowers and feel the warmth."),

'huisheng': ("Late Spring Scene on the River, After a Painting by Huichong", "Su Shi", "Song", [
    "Beyond the bamboo, two or three peach branches bloom;",
    "The river water warms — the ducks know it first.",
    "The ground is thick with sedge, reed shoots are short,",
    "Just when the pufferfish are swimming upriver.",
], [("sedge", "a grassy plant by water"), ("reed shoot", "a young reed"), ("pufferfish", "a fish that can puff itself up")],
    "Outside the bamboo grove, two or three peach branches have burst into bloom; the river water has turned warm, and the ducks are the first to feel it. The ground is covered with wild sedge and the reeds have put out short young shoots — just the time when pufferfish swim up the river.",
    "This is a poem written after looking at a painting. 'The ducks know first when the river turns warm' is the most famous line — how delightful that the ducks feel the warmth before anyone else! The last line about pufferfish is Su Shi's own imagination beyond the painting, showing how vividly the painter had captured spring."),

'yuandan': ("New Year's Day", "Wang Anshi", "Song", [
    "Amid the crackle of firecrackers, a year slips away;",
    "The spring wind brings warmth into the tulu wine.",
    "A thousand gates and ten thousand households in rising sun,",
    "All replace their old peach charms with new.",
], [("crackle", "a series of short, sharp sounds"), ("slip away", "to pass quietly"), ("charm", "a written sign hung to ward off evil")],
    "Amid the popping of firecrackers, the old year passes away; the spring wind brings warmth as people drink their tulu wine. The rising sun shines on a thousand gates and ten thousand homes, and everywhere people replace their old peach-wood charms with new ones.",
    "This poem shows the bustle of the Spring Festival — firecrackers, tulu wine, and new couplets on the doors. Wang Anshi uses it to express the joy of a fresh start, when all things are renewed. It fairly bursts with the happiness of a new year."),

'qingming': ("The Qingming Festival", "Du Mu", "Tang", [
    "On Qingming day, the rain falls thick and fine;",
    "Travelers on the road are heavy at heart.",
    "I ask, where can a tavern be found?",
    "A shepherd boy points far off to Apricot Bloom Village.",
], [("traveler", "a person on a journey"), ("tavern", "a small inn serving wine"), ("heavy at heart", "sad and downcast")],
    "At Qingming time, the drizzle falls without end and travelers on the road feel low. May I ask where a wine shop might be? A young shepherd points far away toward Apricot Flower Village.",
    "This poem is like a little story: on a rainy day, a traveler feels gloomy and wants a place to rest, so a shepherd boy points to a distant village. The last line, 'a shepherd boy points far off to Apricot Flower Village,' is so full of picture and feeling that it became a famous line for ages."),

'jiuyuejiuri': ("Remembering My Brothers on the Ninth Day of the Ninth Month", "Wang Wei", "Tang", [
    "Alone in a strange land, a stranger I remain;",
    "Each festive day, I miss my kin the more.",
    "I know my brothers climb the height today,",
    "And wear the dogwood — but one is missing: me.",
], [("kin", "family members"), ("festive", "like a holiday"), ("dogwood", "a plant worn on the Double Ninth Festival")],
    "Alone in a foreign place, I am a guest among strangers; whenever a festival comes, I miss my family all the more. I know my brothers are climbing the mountain today, all wearing sprigs of dogwood — except that one person, me, is missing.",
    "Wang Wei wrote this at seventeen. 'On every festival, I miss my loved ones more' became the heartfelt cry of travelers everywhere. Instead of saying directly that he misses his brothers, he says they will notice one person missing among them — and that touching twist makes the poem deeply moving."),
}

if __name__ == '__main__':
    print('古诗篇数:', len(POEMS_EN))
