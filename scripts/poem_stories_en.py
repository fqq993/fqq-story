#!/usr/bin/env python3
"""27 首古诗的英文讲解文案，每首约 250 词，讲成 2 分钟英文小故事。
口吻：温和、适合海外儿童睡前听。开场招呼 + 诗人背景 + 逐句画面 + 趣味点 + 睡前收尾。"""

POEM_STORIES_EN = {
'jingyesi': """Hello, little friend. Tonight let's travel to a quiet night long ago, and meet a poet named Li Bai.

Li Bai lived more than a thousand years ago in China. He loved writing poems, and he traveled far from home. One night, he was staying in a strange place, all by himself. He could not sleep. So he got up and looked around his room.

The moon was shining through the window. The floor was so bright and white that Li Bai thought, oh, has frost fallen on the ground? But it was not frost. It was the soft, silvery light of the moon.

He lifted his head and looked up at the big round moon in the sky. It was so bright and peaceful. Then he lowered his head, and he thought of his home, far, far away. He wondered if his family was looking at the same moon tonight.

That is exactly what this famous poem is about. In just twenty little words, Li Bai shows us two small movements — raising his head, and lowering it. And in those two movements, we can feel how much he missed his home.

Even today, almost every child in China knows this poem by heart. It is the most famous poem of all.

And now, the moon is shining outside your window too. It is watching over you. Close your eyes, and have a sweet dream. Goodnight.""",

'yonge': """Hello, little friend. Do you know someone who wrote a beautiful poem when he was only seven years old? Let me tell you about him.

His name was Luo Binwang. One spring day, little Luo was playing near a pond. Suddenly, he saw a big white goose swimming in the water. The goose was so lovely that the boy stopped and watched it for a long time.

Then he wrote a poem about it. Listen to the picture he painted with words.

First, the goose cries out, "Goose, goose, goose!" It sounds just like the real sound. Then the goose bends its long neck and sings up toward the sky. Its white feathers float on the green water. And its red feet paddle the clear ripples below.

Do you see all the colors in this poem? White feathers, green water, red feet, and clear, shining waves. And do you hear the sound? "Goose, goose, goose!" The poem is full of color and full of life.

Luo Binwang was only seven when he wrote this, but his poem is still loved by children today. It shows us how wonderful it is to look closely at the world around us. A simple goose can become a beautiful poem.

Now it is time to rest. Imagine a friendly white goose floating calmly on a quiet pond. Let your eyes grow heavy. Goodnight.""",

'chunxiao': """Hello, little friend. Tonight let's wake up with the poet Meng Haoran, on a gentle spring morning.

Meng Haoran lived long ago in China, and he loved nature very much. One morning in spring, he woke up in his bed. He had slept so soundly! The sun was already up, but he had not noticed the dawn.

As he lay there, he heard birds singing everywhere. Chirp, chirp, chirp! Little birds were calling to each other outside. Spring had truly arrived.

Then he remembered something. During the night, he had heard wind and rain. He had heard the rain tapping on the roof and the wind blowing through the trees. So now he began to wonder: after all that wind and rain, how many flowers had fallen from the branches?

He did not go outside to check. He just lay in bed and imagined. And that is why this poem is so special. He did not write about a big, bright spring scene. He wrote about what he heard and what he wondered, right after waking up.

In a few quiet lines, we can feel the beauty of spring, and a gentle love for the flowers. It is a soft, thoughtful little poem.

And now, outside your window, the night is quiet and still. Listen to the soft sounds. Let them carry you to sleep. Goodnight.""",

'hua': """Hello, little friend. Tonight I have a riddle for you. Can you guess the answer?

A poet named Wang Wei wrote this riddle as a poem. Let me read it to you.

From far away, the hills have beautiful colors. But when you walk close and listen, the water makes no sound at all. Spring has passed, yet the flowers are still blooming. A person walks by, yet the birds do not fly away in fear.

Hmm. Can you guess what it is? The answer is — a painting!

Think about it. Real hills have color, but real water makes a sound. In a painting, the hills have color, but the water is silent. Real flowers fade when spring ends, and real birds fly away when people come near. But in a painting, the flowers never fade and the birds never leave.

Wang Wei used only four short lines, and yet he caught exactly what makes a painting different from the real world. It is so clever. It is almost like a little puzzle made of words.

This poem teaches us to look at things carefully, and to enjoy the little surprises hidden in art.

Now, picture a beautiful painting in your mind — green hills, quiet water, bright flowers, and still birds. Let the picture grow soft and dreamy. Close your eyes. Goodnight.""",

'minnong2': """Hello, little friend. Tonight let's meet some very hardworking people, and learn to thank them.

Long ago, a poet named Li Shen watched the farmers working in their fields. He saw them out in the hot sun, even at noon, when the sun was right overhead.

The farmers were hoeing the ground. Hoeing means loosening the soil and pulling out weeds, so the young plants can grow. The sun was blazing hot. And as the farmers worked, sweat dripped from their faces down into the soil beneath the plants.

Li Shen thought about the rice in our bowls. Every single grain, he said, comes from this hard work. Nobody should forget it.

So this poem is a gentle reminder. The food we eat every day — the rice, the bread, the grains — does not simply appear on our plates. Someone grew it with care and effort, under the hot sun, with sweat and patience.

That is why we should treasure our food. We should not waste even one little grain, because behind each grain is someone's hard day of work.

When you eat your dinner tonight, you can quietly say thank you to the farmers who grew it. It is a small thought, but a kind one.

Now your tummy is full, and the day is done. The fields are resting under the moon. And so should you. Close your eyes and sleep well. Goodnight.""",

'gulangyue': """Hello, little friend. Do you remember what you thought the moon was when you were very small? A great poet named Li Bai wondered about that too.

When Li Bai was a little boy, he did not know what the moon really was. He looked up at it one night and thought it was a round plate made of white jade. Jade is a smooth, precious stone, white and shining. That is what the moon looked like to him.

Then he had another idea. Maybe, he thought, it is a magic mirror belonging to the fairies, flying high up in the blue clouds. Can you imagine a mirror floating in the sky?

Li Bai grew up to be one of the greatest poets in all of China. But in this poem, he looked back at his childhood. He remembered how innocent and curious his young mind had been.

That is what makes this poem so charming. It celebrates a child's imagination. To a child, the moon can be anything — a plate, a mirror, a lantern, a boat. The world is full of magic when you look at it with wonder.

You can do that too. Tonight, look up at the moon and ask yourself: what does it look like to me?

And now the moon is drifting slowly across the sky. It is time for you to drift off to sleep as well. Goodnight.""",

'cunju': """Hello, little friend. Tonight let's visit a happy village in early spring, where the children are flying kites.

A poet named Gao Ding lived a long time ago. One day in the second month of spring, he walked through a village and saw a wonderful scene.

The grass was growing tall and green. Yellow orioles were flying here and there, singing sweet songs. Along the riverbank, willow trees dipped their long branches, and the soft spring mist hung in the air. The whole scene was so lovely that the willows seemed drunk on spring.

Then Gao Ding noticed the children. School had let out early that day, so the boys and girls hurried home, dropped their bags, and ran outside. The wind was blowing from the east — just right for flying kites. So up went the kites, dancing and dipping in the sky.

Can you picture it? Green grass, singing birds, swaying willows, and colorful kites high above, while children run and laugh below.

The first half of the poem paints the quiet beauty of spring. The second half fills it with the joyful energy of children. Together, they make a picture full of life.

Now it is night, and the kites are folded away. The children are asleep. And so are you, little friend. Rest your head and dream of flying. Goodnight.""",

'xiaochi': """Hello, little friend. Tonight let's peek into a tiny pond and find a small, magical moment.

The poet Yang Wanli loved to notice little things. One day he was looking at a small pond, and this is what he saw.

At the edge of the pond, a little spring was flowing out. It came so quietly, in such a thin stream, that it seemed as if the spring were saving its water, reluctant to let it go. Beside the pond, a tree cast its shade on the water, and the water seemed to love the soft, sunny scene.

But the best part came next. A tiny lotus leaf had just pushed its pointed tip up out of the water. It was so small, so new. And yet, already, a dragonfly had landed right on top of it.

Isn't that a lovely picture? A brand-new leaf, and a little dragonfly balancing on its tip. The poet caught one fleeting moment — and made it live forever in a poem.

This teaches us to look closely at the small things around us. A little pond, a new leaf, a dragonfly — these ordinary things can become something beautiful if we take the time to notice.

Now the pond is quiet in the moonlight. The dragonfly has flown away to sleep. And you, little friend, can sleep too. Goodnight.""",

'jiangnan': """Hello, little friend. Tonight let's go to the warm, green south of China, where the lotus grows and the fish play.

This is a very old folk song from the Han dynasty. It was sung by people long, long ago, and it reads just like a happy little song.

In the south, it was the season for gathering lotus roots. everywhere you looked, the lotus leaves grew thick and green, spreading across the water like a soft green carpet.

And among the leaves, the fish were playing. They swam this way and that, darting through the water. They played to the east of the leaves. They played to the west. They played to the south. And they played to the north.

Do you hear how the song repeats itself? East, west, south, north — again and again. That repetition makes it feel like music. As you read it, you can almost see the little fish darting in and out beneath the broad green leaves.

This song shows us how much joy there can be in simple things — water, leaves, and playful fish. Long ago, people sang it while working on the water, and their hearts were light.

Now the water is still, and the fish are sleeping beneath the leaves. It is time for you to sleep as well. Goodnight.""",
}

POEM_STORIES_EN.update({
'yongliu': """Hello, little friend. Tonight let's look at a willow tree, and see how a poet turned the spring wind into a pair of scissors.

The poet He Zhizhang lived long ago. One day, he saw a willow tree, and it looked so beautiful to him that he wrote a poem about it.

He said the tall willow looked as if it were dressed in green jade — smooth, precious, and shining. And the thousands of hanging branches? They looked like long green silk ribbons, swaying in the breeze.

Then he asked a curious question: who has cut out these tiny, delicate leaves? They are so neat and fine, like they were carefully trimmed. And he answered his own question with a wonderful idea. The spring wind of February, he said, is like a pair of scissors. It is the wind that "cuts" the little leaves into shape.

Isn't that a clever thought? The wind is invisible — you cannot see it. But He Zhizhang made us see it, by imagining it as a pair of scissors snipping the leaves.

This poem teaches us that a good comparison can make the invisible visible, and turn an ordinary tree into something magical.

Now the willow branches are still in the night air. The wind has grown gentle. Close your eyes, little friend, and let your thoughts float softly. Goodnight.""",

'zengwanglun': """Hello, little friend. Tonight let's hear a story about a very good friend.

The famous poet Li Bai was about to leave a town by boat. He had boarded the boat and was ready to sail away. But just then, he heard something wonderful from the shore.

He heard someone singing, and stamping their feet to the beat. It was his friend Wang Lun! Wang Lun had come to see him off, and he was walking along the shore, singing a song and tapping his feet to make the rhythm.

Li Bai was deeply touched. He looked at the water below him. Nearby was the Peach Blossom Pool, a deep, deep lake. People said it was a thousand feet deep. But Li Bai said, even a thousand feet of water is not as deep as the love and friendship Wang Lun showed him that day.

What a beautiful way to say thank you! Instead of just saying "I will miss you," Li Bai compared his friend's kindness to the deepest water he could imagine.

This poem reminds us how precious a true friend is — someone who comes to say goodbye, and sings you on your way. Friendship like that is a treasure.

Now the little boat is resting on quiet water, and the singing has faded into the night. It is time for you to rest too. Think of someone who is kind to you, and smile as you fall asleep. Goodnight.""",

'wanglushan': """Hello, little friend. Tonight let's travel to a tall mountain and see a great waterfall, through the eyes of the poet Li Bai.

Li Bai went to Mount Lu, a famous mountain in China. One day, the sun was shining on a peak called Incense Burner Peak. The sunlight made a purple mist rise up from the mountain, like smoke from an incense burner.

Far away, he saw a waterfall. It hung in front of the mountain like a huge white silk ribbon, shining in the light.

Then the water came rushing down. It fell straight down, faster and faster, as if it were three thousand feet long. Li Bai looked up in wonder, and he had a fantastic idea. Could this be the Milky Way, he wondered — the river of stars in the sky — falling down from the highest heaven?

That is Li Bai's magic. He did not just say "the waterfall is big." He painted a picture in our minds: purple mist, a white ribbon, and a river of stars pouring from the sky.

The falls roar and sparkle, and the whole scene feels alive with power and beauty.

Now the mountain is quiet in the moonlight, and the waterfall flows on and on. Listen to its soft, faraway sound, and let it rock you to sleep. Goodnight.""",

'shanxing': """Hello, little friend. Tonight let's take a walk in the mountains in late autumn, with the poet Du Mu.

Du Mu was walking up a cold mountain along a narrow stone path. The path wound this way and that, climbing higher and higher. Up where the white clouds were born, he could see a few small houses, tucked away among the hills.

Then he saw something that stopped him. There was a maple forest, glowing in the evening light. The leaves had been touched by the frost, and they were a brilliant, fiery red.

Du Mu loved the sight so much that he stopped his carriage right there. He sat and looked, because he thought the autumn maple leaves were even redder and more beautiful than the flowers of spring.

That last idea is the most famous part of the poem. You see, many people think autumn is sad and gray, because the leaves fall and the flowers die. But Du Mu saw something different. He saw that autumn can be bright and full of life — even brighter than spring.

This poem teaches us to look for beauty in every season, and to find joy in the world just as it is.

Now the red leaves are resting in the cool night air. The mountain is peaceful. Close your eyes, little friend, and dream of warm autumn colors. Goodnight.""",

'zengliujingwen': """Hello, little friend. Tonight let's hear a poem that says winter can be beautiful too.

The poet Su Shi wrote this to his friend Liu Jingwen. He wanted to cheer his friend up, so he pointed out the beauty of early winter.

He began with the lotus. The lotus flowers were gone, and even the big leaves that looked like little umbrellas had withered away. Then he looked at the chrysanthemum flowers. They had faded too. But their stems were still standing tall, unafraid of the frost.

So far, it might sound a bit sad. But then Su Shi smiled and said: don't worry! The best scene of the whole year is right here, in early winter. Because this is the time when the oranges turn golden yellow, and the tangerines are still a fresh, bright green.

Can you picture it? Golden oranges, green tangerines, and the brave chrysanthemum standing against the cold. It is a picture full of color and hope.

The poem is really a friendly message: every time of life has its own beauty. We do not need to miss the past. We can find joy right now, in the season we are in.

Now the fruit is resting on the trees, and the night is cool and calm. Snuggle in, little friend. There is beauty all around you, even tonight. Goodnight.""",

'huixiang': """Hello, little friend. Tonight let's hear a story about coming home after a very, very long time.

The poet He Zhizhang left his hometown when he was a young man. He traveled far away, and he did not return until he was an old man, more than eighty years old.

When he finally came back to his village, something surprising happened. His local accent had not changed — he still spoke just like the people back home. But his hair had turned white and thin with age.

As he walked through the village, some children saw him. They did not know who he was. To them, he was just a stranger. They laughed and asked him politely, "Excuse me, sir, where have you come from?"

Just imagine how He Zhizhang felt! He was home, in his own village — and the children thought he was a guest from somewhere far away.

He ended his poem with that simple, innocent question. And that is what makes it so touching. In one small moment, we feel how long he had been away, and how much had changed.

This poem is about the mixed feelings of coming home — happiness, and a little sadness too.

Now the old village is quiet and dark, and everyone is asleep. You are safe at home in your bed. Rest easy, little friend. Goodnight.""",

'xiaohe': """Hello, little friend. Tonight let's visit the West Lake on a summer day, in a poem by Yang Wanli.

The poet was standing by the West Lake in the sixth month, in the height of summer. He looked around and said: truly, the scenery here in June is unlike any other season.

First he looked at the lotus leaves. They stretched out and out, all the way to the edge of the sky. The whole lake was one endless sea of deep, rich green.

Then he looked at the lotus flowers. The sun was shining on them, and they glowed with a red so bright and special, it seemed no other flower could match it.

Green and red. The endless leaves and the sunlit blossoms. The colors in this poem are so bright and bold that when you read it, the picture almost jumps out at you.

That is why these two lines became famous for a thousand years. Yang Wanli caught the very essence of a summer lotus lake — its vast green, its brilliant red, its glowing light.

This poem teaches us to notice the bold, beautiful colors in nature, and to feel the joy of a perfect summer day.

Now night has fallen on the lake, and the flowers have folded their petals to sleep. The water is still. And so is the world around you. Close your eyes, little friend. Goodnight.""",

'jueju-huangli': """Hello, little friend. Tonight let's look at four little pictures painted by the poet Du Fu.

Du Fu was sitting by a window, and what he saw became a poem. Let me show you the four pictures.

First picture, close by: two golden orioles were singing in the green willow branches. You can almost hear them chirp.

Second picture, far away: a line of white egrets was flying up into the clear blue sky. Tall white birds, rising higher and higher.

Third picture, out the window: he could see the western mountains, with snow on their peaks that never melts, even after a thousand years.

Fourth picture, at the gate: great ships were tied up, ready to sail far away to the distant land of Wu.

Do you see what Du Fu did? He put near things and far things together. Sound and color. Small birds and great ships. A single moment, and a thousand years. In just four short lines, the whole world opens up.

This poem teaches us how a poet can use simple pictures — birds, sky, snow, boats — to make us feel the wide, wonderful world.

Now the birds are sleeping, and the ships rest quietly at the gate. The night is peaceful. It is time for you to rest too. Goodnight.""",

'minnong1': """Hello, little friend. Tonight let's hear a poem that asks us to think about fairness and about hardworking people.

The poet Li Shen watched the farmers in the fields. In spring, he said, a farmer plants a single tiny seed. Then, in autumn, that one seed grows into thousands and thousands of grains of rice.

All across the land, there is not a single field left empty. Every field is planted and cared for. The farmers work and work, and the harvest is huge.

And yet, Li Shen says something that makes us stop and think. Even with all that grain, the farmers themselves still go hungry.

How can that be? The people who grow all the food do not get enough to eat. Li Shen wrote this poem to speak up for them, and to ask us to care.

This poem is a little heavier than some others, but it carries an important lesson. It teaches us to value the food we have, and to respect the people whose hard work puts it on our tables. Every grain of rice is someone's effort.

Tonight, when you finish your meal, you can be grateful for all the hands that helped bring it to you. That gratitude is a beautiful thing.

Now the fields are quiet under the stars, and the farmers are resting. And so should you, little friend. Sleep well. Goodnight.""",

'yeshusuo': """Hello, little friend. Tonight let's share a quiet autumn night with a poet who is far from home.

The poet Ye Shaoweng was traveling, far away from his own village. It was autumn, and the wind was blowing through the plane trees. The leaves rustled — shhh, shhh — and the air felt cold. Standing by the river, he felt the autumn wind, and it made him think of home.

Then he noticed something in the distance. Through the dark, he saw a small light glowing near a fence. And he smiled to himself. He knew exactly what it was.

Some children must be out there, he thought, catching crickets. In autumn, children love to hunt for crickets, and they carry a little lamp to see in the dark. That is why a light was still shining so late at night.

For the poet, that tiny warm light was comforting. It reminded him of children and home, and it made his lonely heart feel a little better.

The poem shows us how a small, ordinary sight — a lamp by a fence — can carry so much feeling.

Now, outside your window, the night is cool and quiet. Perhaps somewhere, a little light is glowing too. Let it comfort you as you drift off. Goodnight.""",
})

POEM_STORIES_EN.update({
'wangtianmen': """Hello, little friend. Tonight let's ride a boat down a great river with the poet Li Bai, and see a mountain that looks split in two.

Li Bai was sailing on the Yangtze River. Ahead of him stood Tianmen Mountain. Actually, it was two mountains, standing on either side of the river, facing each other like a great gate.

The river came rushing through the gap between them, as if it had split the mountain open. The green water flowed eastward, and when it reached this narrow gate, it swirled and turned back.

Then Li Bai looked at the mountains themselves. The green hills on both banks seemed to rise up and move toward him, as if they were coming out to welcome his boat. And there, in the distance, a single little sail appeared, drifting in from right beside the bright sun.

Can you see the picture? The great gate of mountains, the swirling green water, the hills that seem to walk, and one small boat sailing out of the sunshine.

The whole poem is full of strength and motion. Li Bai makes the mountain and the river feel alive. It is as if nature itself is greeting him.

Now the river flows on quietly in the night, and the little boat is at rest. Let the gentle image of water and mountains carry you to sleep. Goodnight.""",

'yinhu': """Hello, little friend. Tonight let's visit the West Lake with the poet Su Shi, and see why he compared it to a beautiful lady.

Su Shi was sitting by the West Lake. First, the sun was shining. The water sparkled and shimmered with little waves of light. It was lovely beyond words.

Then the weather changed, and rain began to fall. In the rain, the mountains around the lake grew soft and hazy, wrapped in mist. It was a different kind of beauty — mysterious and wonderful.

Su Shi thought about the two scenes. Sunny, and rainy. Sparkling, and misty. Both were beautiful in their own way. So he had a clever idea. He compared the lake to Xishi, a famous beauty from long ago.

You see, a beautiful lady looks lovely whether she wears light makeup or rich, bright makeup. In the same way, the West Lake is lovely whether it is wearing the "light makeup" of rain or the "rich makeup" of sunshine.

What a charming comparison! From that day on, people began to call the West Lake by another name — the Lake of Xishi.

This poem teaches us to see that beauty can take many forms, and that change can be a kind of magic.

Now the rain has stopped, and the lake is calm under the moon. The mist is lifting. Everything is quiet. Close your eyes, little friend, and rest. Goodnight.""",

'wangdongting': """Hello, little friend. Tonight let's look at a lake on an autumn night, through the eyes of the poet Liu Yuxi.

Liu Yuxi was looking at Dongting Lake. It was autumn, and a bright moon hung in the sky. The soft light of the water and the glow of the moon seemed to blend together perfectly, like two friends in harmony.

There was no wind at all, so the surface of the lake was smooth and still. It looked like an ancient bronze mirror that had not yet been polished — a little dim, a little misty, but beautiful in its own quiet way.

Then Liu Yuxi looked far away, across the lake. In the distance, he saw a small green island covered with trees. And suddenly, he had a wonderful idea.

He said the whole lake was like a big silver plate. And the little green island sitting in the middle of it was like a single green snail resting on that silver plate.

Can you picture it? A huge silver plate, and one tiny green snail in the center. The comparison is at once grand and delicate. It takes a vast, wide lake and gathers it into one small, perfect image.

This poem shows us the power of imagination — how a poet can turn a whole lake into a simple, lovely picture.

Now the lake lies still under the autumn moon, like a silver plate in the sky. Everything is peaceful. Sleep well, little friend. Goodnight.""",

'jueju-chiri': """Hello, little friend. Tonight let's feel the warmth of a spring day in a poem by Du Fu.

Du Fu was enjoying a lovely spring afternoon. The sun was shining gently, and the days were growing longer. The hills and rivers looked fresh and beautiful in the warm light.

The spring breeze carried a sweet smell — the fragrance of flowers and growing grass. You can almost smell it, can't you?

Then he looked down at the ground. After the spring rain, the mud had become soft and wet. Swallows were flying back and forth, gathering bits of this soft mud to build their nests. They were busy and happy.

And on the warm sand by the water, a pair of mandarin ducks were sleeping peacefully. Mandarin ducks are colorful birds that like to stay together, side by side.

Do you see what Du Fu did? The swallows flying are movement. The ducks sleeping are stillness. One is busy, one is calm. Together, they show us both the energy and the comfort of spring.

In just twenty little words, you can smell the flowers and feel the warmth of the sun. It is a poem full of gentle, living beauty.

Now the swallows have gone to their nests, and the ducks are sleeping by the water. The whole world is soft and quiet. So close your eyes, little friend, and sleep. Goodnight.""",

'huisheng': """Hello, little friend. Tonight let's look at a painting that turned into a poem, written by the poet Su Shi.

Su Shi was looking at a painting of the river in early spring. The painting was so lively that it inspired him to write this poem.

He began with what he saw. Beyond a grove of bamboo, two or three peach branches had burst into pink blossom. Spring was arriving. And in the river, the water had grown warm.

Now here is the most famous line of the poem. Who knows that the river is warm? The ducks do! They are the first to feel it, because they swim in the water every day. Isn't that a delightful idea? The ducks know spring before anyone else.

Su Shi also saw wild sedge growing thick on the ground, and short green shoots of reeds pushing up. And then he added something that was not even in the painting. He imagined that this was just the time when pufferfish would come swimming up the river.

You see, the painting was so vivid that Su Shi could imagine the taste and feeling of spring beyond the picture.

This poem teaches us that a true work of art can make us imagine more than we actually see.

Now the river is quiet in the evening, and the ducks are resting on the water. It is time for you to rest too. Sweet dreams, little friend. Goodnight.""",

'yuandan': """Hello, little friend. Tonight let's celebrate the first day of a new year, in a poem by Wang Anshi.

Long ago in China, the first day of the new year was a very happy time. There were firecrackers everywhere — pop, crackle, bang! The loud sounds were said to chase away bad luck and welcome the new year.

The poet Wang Anshi began his poem with those firecrackers. Amid all the cracking and popping, the old year slipped away and the new one arrived.

The spring wind came, bringing warmth. People drank a special warm wine called tulu, which was a custom at that time, to wish each other health and long life.

Then the sun rose. Its bright morning light shone on a thousand gates and ten thousand homes. All across the village and the city, people were busy doing the same thing.

What were they doing? They were taking down their old peach-wood charms — small signs hung by the door to protect the family — and putting up fresh new ones. It was a symbol of a fresh start, of leaving the old behind and welcoming the new.

The whole poem bursts with joy and hope. It is a celebration of new beginnings.

Now the firecrackers are quiet, and the new year has settled into night. The whole world is resting under the stars. Rest well, little friend, and wake up to a bright new day. Goodnight.""",

'qingming': """Hello, little friend. Tonight let's follow a traveler on a rainy spring day, in a poem by Du Mu.

It was the Qingming festival, a special day in early spring. On this day, the weather was gray, and a fine rain fell without stopping. It fell on the roads, on the fields, and on the travelers walking along the way.

Du Mu imagined a traveler on the road. The rain made him feel heavy and low. He had been walking a long time, and he wanted to find a warm place to rest, a little wine shop where he could sit down.

So he looked around and asked a passing shepherd boy, "Excuse me, where can I find a wine shop around here?"

The shepherd boy did not say a word. He simply pointed with his little hand, far away, toward a village among the apricot trees. Can you see it? A small boy pointing down a rainy road, toward a distant village with blossoming apricot trees.

That final picture is so vivid and full of feeling that it became one of the most famous lines in all of Chinese poetry.

The poem is like a tiny story — the rain, the tired traveler, the kind little shepherd, and the faraway village.

Now the rain has stopped, and the village is quiet and asleep. The apricot trees rest in the night. Close your eyes, little friend, and dream of a peaceful village. Goodnight.""",

'jiuyuejiuri': """Hello, little friend. Tonight let's hear a poem about missing your family, written by a young poet named Wang Wei.

Wang Wei was only seventeen when he wrote this poem. He was living far away from his home, in a strange city, far from his brothers.

He said: here I am, all alone in a faraway place, a stranger among strangers. Whenever a holiday comes around, I miss my loved ones even more than usual.

Now, the ninth day of the ninth month is a special festival in China. On this day, people climb mountains and wear a sprig of a plant called dogwood, to keep away bad luck.

Wang Wei imagined his brothers back home. He knew that today they would be climbing a mountain together, each of them wearing dogwood. But then he thought — wait. There is someone missing in the group. One person is not there. And that person is me.

Isn't that a clever and touching way to say "I miss you"? Instead of saying "I miss my brothers," he imagines his brothers noticing that he is not among them.

That is what makes this poem so special. It is a holiday wish from the heart.

Now the mountain is quiet under the moon, and your family is close by, just down the hall. You are safe and loved. Close your eyes, little friend, and sleep. Goodnight.""",
})

if __name__ == '__main__':
    print('古诗讲解总数:', len(POEM_STORIES_EN))
