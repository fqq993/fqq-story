#!/usr/bin/env python3
"""英文故事数据：分批写入，最终合并为 www/stories/stories_en.json。
翻译原则：儿童睡前口吻，句子短，保留原故事寓意，以 Goodnight 收尾。"""
import json

# 分类英文映射
CAT_EN = {
    '寓言故事': 'Fables',
    '安徒生童话': "Andersen's Tales",
    '历史故事': 'History Tales',
    '中国神话': 'Chinese Myths',
    '民间传说': 'Folk Tales',
    '格林童话': "Grimm's Tales",
    '成语故事': 'Idiom Stories',
    '世界童话': 'World Tales',
}

# 每篇: id -> (英文标题, 英文正文)
PART1 = {
'monkey-moon': ("The Monkeys and the Moon", """One night, a big round moon hung in the sky, bright and beautiful.

A group of monkeys were playing in the forest. Suddenly, the smallest monkey pointed at a well and shouted, "Oh no! The moon has fallen into the well!"

The monkeys gathered around. In the water, there really was a shining moon, trembling with the ripples.

The monkey king scratched his head. "Let's pull the moon out!" he said.

So the monkeys hung upside down, one after another, forming a long chain from the well's edge down to the water. The smallest monkey reached out to grab the moon. But the moment his hands touched the water, the moon broke into a thousand sparkling pieces.

He tried and tried, but caught nothing. He cried out in frustration.

Just then, an old monkey looked up and saw the moon still safe in the sky. He smiled. "Children, don't bother. The moon is right up there. The one in the water is only its reflection."

The monkeys looked up, and sure enough, the moon was smiling down at them.

They looked at one another and laughed, a little embarrassed.

This story teaches us to think carefully and see the truth, not to follow others blindly.

The moon is back in the sky, and it's time for little monkeys to sleep. Close your eyes and sweet dreams. Goodnight."""),

'emperor-clothes': ("The Emperor's New Clothes", """Long, long ago, there was an emperor who loved beautiful new clothes more than anything.

One day, two strangers came to town. They said they could weave the most wonderful cloth in the world. This cloth had a magic power: anyone who was foolish or unfit for their job could not see it.

The emperor was delighted. He gave them lots of gold and asked them to start weaving.

The two men set up two looms and pretended to work hard, but there was nothing on the looms at all.

After a few days, the emperor sent an old minister to see how the weaving was going. The minister opened his eyes wide and gasped in surprise: I see nothing! Am I foolish? He dared not tell the truth. Instead he said, "How beautiful! What magnificent cloth!"

Later, the emperor sent another official. He also saw nothing, but he said the same kind words.

The emperor decided to go and see for himself. At the looms, he was shocked too, but he did not want to admit he saw nothing. He nodded and said, "Hmm, I like it very much!"

On the day of the grand parade, the men pretended to hand the new clothes to the emperor. He took off his old clothes and put on his "new ones" — but he wore nothing at all.

He walked down the street with his head held high, and the crowd cheered. No one wanted others to know they saw nothing.

Suddenly, a child cried out, "But he hasn't got any clothes on!"

The words spread through the crowd like lightning. At last, people dared to speak the truth. "He really has no clothes!"

The emperor trembled a little, but he straightened his back and marched on.

This story teaches us to be honest and brave enough to tell the truth.

It's late, and the emperor has fallen asleep. Little one, close your eyes too. Goodnight."""),

'little-mermaid': ("The Little Mermaid", """Deep in the ocean lived the Sea King and his six daughters. The youngest princess was the most beautiful of all. Her skin was as soft as rose petals, and her eyes were as blue as the sea.

The little princess loved to hear her sisters tell stories about the land above. She often wondered: what is the world up there like?

One day, she rose to the surface and saw a great ship. On board was a young prince, celebrating his birthday.

At night, a storm came. The ship was tossed and the prince fell into the sea. The little princess swam to him, held him up, and brought him safely to shore.

When the prince woke, he thought a kind girl had saved him. The little princess hid behind a rock and watched in silence, her heart heavy.

How she longed to become human and walk beside the prince! She went to the sea witch. The witch gave her a potion: drink it, and her fish tail would become two legs. But every step would feel like walking on sharp knives, and she could never return to the sea.

The princess drank the potion and came to land. She went to the prince and danced. Her dance was light and graceful, and everyone watched in wonder. The prince liked her and kept her near.

But the princess could not speak, for she had given her voice to the witch. With her gentle eyes alone, she showed her love.

Later, the prince was to marry a princess from a neighboring kingdom. The little princess did not cry. She only smiled and wished him well.

At dawn, her body turned to sea foam. She felt no bitterness, for she had done something beautiful.

This is a story about kindness and love. A kind heart always holds light.

The sea breeze is soft tonight, little one. It's time to sleep. Goodnight."""),

'yuefei': ("The Story of Yue Fei", """Long ago, in the Song Dynasty, there was a great general named Yue Fei.

Yue Fei lost his father when he was young. His mother raised him with great care and hard work. She often taught him to be an honest, brave, and patriotic person.

When Yue Fei grew up, he joined the army and became a valiant soldier. He was skilled in fighting and wise in strategy, and won many battles.

Yue Fei always remembered his mother's words. It is said that she tattooed four characters on his back: "Serve the country with loyalty," so he would never forget to give his all to his homeland.

Leading his army, Yue Fei drove back the enemy again and again and protected the people. His soldiers were well disciplined and never bullied the common folk. People said, "It is easy to move a mountain, but hard to defeat Yue Fei's army."

Yue Fei was not only brave but also learned. His poems were full of love for his country. The song "Man Jiang Hong" is still recited today.

Though his life had many hardships, his loyalty to his country and his care for the people never changed.

For thousands of years, his story has moved the Chinese people. He is a hero in our hearts.

This story teaches us to love our country and to be responsible and upright.

The night is deep, and the hero's tale is done. Little one, close your eyes and sleep in peace. Goodnight."""),

'ugly-duckling': ("The Ugly Duckling", """Summer came, and Mother Duck hatched a brood of ducklings. But one of them was big and grey and ugly, quite unlike the others.

Everyone called him "the ugly duckling."

His brothers and sisters pecked him, the rooster bit him, and even the girl who fed them did not like him. The ugly duckling was very sad. Why, he wondered, am I so ugly?

One day, he left home and came to a marsh. The wild ducks saw him and said, "You are quite unusual. You may stay with us." The duckling felt a little better.

Autumn came, and a flock of beautiful big birds flew overhead. They were white as snow, with long graceful necks. The duckling was speechless. He had never seen such lovely birds.

Winter arrived, and it grew so cold that the duckling nearly froze on the ice. A kind farmer saved him and brought him home. But afraid of being hurt, the duckling slipped away again.

At last, spring came. The duckling went to the lake and saw a beautiful white swan reflected in the water. He opened his eyes in wonder. Could that be me?

He was no ugly duckling at all. He had been a swan's egg all along; when he was small, everyone had simply thought he was a duck.

The duckling flapped his wings and rose into the sky. He swam and flew happily with the other swans.

He finally understood: never give up, and one day you will find the best version of yourself.

Little one, everyone is unique. You may be small now, but as you grow, you too will become a beautiful white swan.

The story is done. Now sleep. Goodnight."""),

'chang-e': ("Chang'e Flies to the Moon", """Long, long ago, ten suns appeared in the sky at once. The earth cracked with heat, the rivers dried up, and the people could hardly live.

A brave archer named Hou Yi drew his divine bow and shot down nine suns in one breath, leaving just one, so the earth grew cool and alive again.

The people were grateful to Hou Yi. An immortal gave him a packet of elixir that would let him fly to heaven. Hou Yi could not bear to leave his wife Chang'e, so he asked her to keep it safe.

Hou Yi had a pupil named Pang Meng, a man with a crooked heart. While Hou Yi was away, Pang Meng broke in and forced Chang'e to hand over the elixir.

Chang'e knew she could not defeat him, and she would not let the magic medicine fall into wicked hands. With a determination, she swallowed the whole packet.

Something wonderful happened. Her body grew light, and she floated up, higher and higher, all the way to the moon.

When Hou Yi returned and learned what had happened, he was heartbroken. He gazed at the moon, where he seemed to see his wife's figure.

The people missed Chang'e too. In their courtyards they set out round mooncakes and fruit, praying to the moon for peace and reunion.

From then on, every year on the fifteenth day of the eighth lunar month, people admire the moon and eat mooncakes to express their longing.

This beautiful legend tells of Chang'e's kindness and sacrifice.

The moon is round and bright tonight, little one. It's time to sleep. Goodnight."""),

'jingwei': ("Jingwei Fills the Sea", """Long ago, the sun god Yan Di had a lovely little daughter named Nüwa.

Nüwa was lively and brave, and she loved watching the sea more than anything. One day, she rowed a small boat out to the East China Sea alone.

At first the water was calm. Suddenly, a fierce wind rose and sent huge waves crashing. The boat overturned, and Nüwa fell into the sea.

Nüwa would not accept such an end. Her spirit became a little bird, with markings on its head, a white beak, and red feet. Its call sounded like "Jingwei, Jingwei," so people named it the Jingwei bird.

Looking at the vast sea, the Jingwei bird made up its mind to fill it in, so no one else would be swallowed by the waves.

From then on, every day she carried tiny twigs and pebbles from the western mountains, flew to the eastern sea, and dropped the stones into the water.

The sea laughed at her. "Little bird, when will you ever fill me up?"

Jingwei answered firmly, "Even if it takes a thousand or ten thousand years, I will keep filling you!"

Day after day, year after year, Jingwei never stopped.

This story teaches us that with firm resolve and great patience, even the hardest task is worth sticking to.

Little one, even the tiny Jingwei bird has such courage. You are wonderful too. Close your eyes and sleep well. Goodnight."""),

'nvwa': ("Nüwa Mends the Sky", """Long, long ago, the sky and earth were peaceful, when suddenly a great disaster struck.

The great pillars holding up the sky broke. The earth split with cracks. Floods and wild beasts roamed freely, and fierce fires burned in the forests. People were thrown into great fear.

There was a kind goddess named Nüwa. Seeing humans suffer, her heart ached, and she resolved to save them all.

Nüwa traveled far and wide to find five-colored stones. She walked a very long way and gathered stones of red, yellow, blue, white, and black.

She lit a sacred fire and melted the stones into a glowing paste. Then she flew up and patched the cracks in the sky, bit by bit.

When the sky was mended, Nüwa caught a giant divine turtle, cut off its four feet, and set them at the four corners of the earth as new pillars to hold up the heavens.

She drove away the fierce beasts and blocked the raging floods, bringing peace back to the earth.

From then on, the sky became clear and bright, and sometimes a beautiful rainbow appears — the glow of the five-colored stones Nüwa left behind.

People lived peaceful and happy lives again, and for generations they remembered Nüwa's kindness.

This story is about goodness and taking responsibility.

The night is deep, little one. Sleep in peace. Goodnight."""),

'niulang-zhinv': ("The Cowherd and the Weaver Girl", """Once upon a time, there was an orphan named Niu Lang. His parents had died early, so he lived with his elder brother and sister-in-law, tending cattle every day. His life was hard.

Niu Lang was kind at heart, and his old ox seemed to understand him. One day, the ox told Niu Lang that at dusk, by the lake, he would meet a beautiful girl.

The girl was Zhi Nü, the Weaver Girl from heaven, granddaughter of the Queen Mother of the West. Tired of the dull life in the sky, she had secretly come down to the human world.

Seeing the honest and gentle Niu Lang, she liked him and stayed. The two became husband and wife.

He plowed the fields and she wove cloth. They had a son and a daughter, and lived a happy life.

But good times did not last. When the Queen Mother learned Zhi Nü had come down without permission, she flew into a rage and came to take her back to heaven.

In despair, Niu Lang put the two children in bamboo baskets and flew after her, carrying them on a pole. He was about to catch up when the Queen Mother pulled a silver hairpin from her hair and drew it across the sky. At once a roaring river of stars appeared, separating the two lovers.

They gazed at each other across the river, weeping bitterly.

Their true love moved the magpies of heaven. Thousands of magpies flew together to form a bridge, so the couple could meet upon it.

In the end, the Queen Mother softened and allowed them to meet once a year, on the seventh day of the seventh lunar month.

To this day, on that night, magpies fly to build the bridge. That is the origin of the Qixi Festival.

This story teaches us that true love can cross every obstacle.

The stars twinkle in the night sky, little one. Sleep now. Goodnight."""),

'tianluo': ("The Snail Maiden", """Once there was a young man named Xie Duan. Both his parents had died, and he lived alone, hardworking and honest.

Every day he went to the fields before dawn and returned after sunset. Though he worked so hard, he often went hungry and cold.

One day, in the field, Xie Duan found an unusually large snail. Its shell gave off a faint glow. Curious, he brought it home and kept it in a water jar.

The next evening, when he came home from work, he found a hot meal on the table and the room swept clean.

The third day, the fourth day — every day was the same. Xie Duan wondered: who is helping me?

One day, he came home early and hid outside to watch. From the water jar stepped a beautiful girl, who was lighting the fire to cook.

Discovered, her face turned red with shyness. She told Xie Duan that she was a fairy living in the snail. Seeing his honesty and hard life, she had quietly come to help him.

Xie Duan was deeply moved and thanked her sincerely. Later, they married, he plowing and she weaving, and lived a happy life.

This story teaches us that kind and hardworking people are always rewarded by life.

Little one, be a kind and hardworking child too. Now sleep. Goodnight."""),

'kezhou': ("Marking the Boat to Find the Sword", """Once, a man from Chu crossed a river by boat, carrying a precious sword.

In the middle of the river, by accident, the sword slipped with a splash into the water.

The others on the boat were worried for him, but he was not flustered at all. Slowly he took out a small knife and carved a mark on the side of the boat where the sword had fallen. "Don't worry," he said. "My sword fell from right here."

Everyone was puzzled, wondering what he was up to.

The boat sailed on and on, and at last reached the far bank.

Then the man jumped into the water right below the mark on the boat to look for his sword.

But the boat had traveled so far, and a sword sunk in the water does not follow the boat! He felt around under the mark and felt around, but could not find it at all.

The people on the bank laughed. "The boat kept moving, but the sword stayed where it fell. How can you find it by a mark on the boat?"

Only then did the man see his mistake, and he nodded with a red face.

This story teaches us that the world is always changing. We must deal with things flexibly according to the real situation, not stick to old ways.

Little one, the story is done. Close your eyes and sleep. Goodnight."""),

'shouzhu': ("Waiting by the Stump", """Once, in the state of Song, there was a farmer who worked hard in his field from dawn to dusk.

One day, while hoeing, he heard a loud thump. A wild rabbit raced over and crashed headlong into a big tree stump at the edge of the field. Its neck twisted, and it lay still.

The farmer ran over and was overjoyed. "What luck!" he cried. "A fine fat rabbit, without lifting a finger!"

That evening, he enjoyed a delicious meal of rabbit.

The next day, he shouldered his hoe to the field — but he no longer worked. He sat by the stump, eyes fixed on it, waiting for another rabbit to crash.

He waited all day. No rabbit came.

The second day, the third day… he kept waiting by the stump. The crops in his field went to ruin, and weeds grew taller than the seedlings, but he cared not at all.

And what happened? No rabbit ever crashed again. He not only got no rabbit, he lost the whole year's harvest.

This story teaches us that good luck is only chance, and we must not treat chance as certainty. Only honest, steady work brings true reward.

Little one, you reap what you sow. Be hardworking too. Goodnight."""),

'hujia': ("The Fox Borrows the Tiger's Might", """In a thick forest lived a fierce tiger, the king of the forest. All the little animals feared him.

One day, the tiger caught a fox and opened his big mouth to eat it.

The fox trembled with fear, but his eyes rolled with an idea. He put on a grand air and said, "Wait! How dare you eat me? The Heavenly Emperor has sent me to rule over all the beasts. If you eat me, you defy heaven's will!"

The tiger was doubtful. "Really?"

The fox puffed out his chest. "If you don't believe me, just follow me and see whether the beasts fear me."

The tiger was persuaded and walk ed behind the fox.

The fox strode ahead boldly, and the tiger followed, half believing. Along the way, hares, deer, and goats saw them and ran off as fast as they could.

Little did the tiger know that the animals feared him, not the fox in front! In his confusion, he really thought they feared the fox.

In the end, the tiger had to let the fox go.

This story teaches us that some people borrow someone else's power to frighten others, though they have no real strength of their own. We must never do such a thing.

Little one, be someone with real skill and goodness. Now sleep. Goodnight."""),

'wangyang': ("Mend the Fold After the Sheep Are Lost", """Once there was a man who raised a flock of sheep. Every morning he counted them to see if any were missing.

One morning, he counted and found one sheep gone. He checked the pen and found a hole in the fence. In the night, a wolf had squeezed through and carried the sheep away.

His neighbor urged him, "Hurry and mend the sheepfold. Patch up that hole!"

But the man said carelessly, "The sheep is already gone. What good is mending the fold?" He refused to lift a finger.

The next morning, he counted again — another sheep was missing! The wolf had come through the same hole.

Now he was worried and heartbroken. He quickly fetched his tools and patched the hole firmly, then strengthened the whole fold.

From then on, the wolf could not get in again, and he never lost another sheep.

This story teaches us: making a mistake is not frightening. If we fix it in time, we can prevent a greater loss.

Little one, if you are willing to correct your mistakes, you are a good child. The story is done. Goodnight."""),

'cinderella': ("Cinderella", """Once there was a girl whose mother died early. Her father married again, and the new wife brought two daughters.

The stepmother and the two sisters were unkind. They made the girl sweep, wash, and cook all day, until she was covered in dust. Everyone called her "Cinderella."

Though life was hard, Cinderella stayed gentle and good.

One day, the palace held a grand ball and invited all the girls in the land. The two sisters dressed up excitedly, while Cinderella could only watch longingly, her heart heavy.

Just then, a kind fairy appeared. She waved her wand: a pumpkin became a lovely carriage, mice became fine horses, and Cinderella was dressed in a shimmering gown and glass slippers.

"Go to the ball," said the fairy, "but remember, you must return before midnight."

At the ball, Cinderella was the most beautiful of all, and the prince fell for her at once. They danced together, filled with joy.

Before they knew it, the clock struck twelve. Cinderella hurried away, and in her haste, one glass slipper was left on the palace steps.

The prince took the slipper and went from house to house to find its owner. At Cinderella's home, the two sisters could not fit into it at all, but when Cinderella slipped it on, it fit perfectly.

The prince recognized her, and the two lived happily ever after. Kind Cinderella had finally found her own happy days.

This story teaches us that kind people are always treated with kindness.

Little one, be a kind child. Goodnight."""),

'little-red': ("Little Red Riding Hood", """Once there was a sweet little girl who loved wearing a red velvet hood. Everyone called her "Little Red Riding Hood."

One day, her mother said, "Grandma is sick. Take this cake and a bottle of wine and go visit her. Be careful on the road, and don't talk to strangers."

Little Red nodded obediently and set off.

She walked along the forest path when suddenly she met a wolf. The wolf wanted to eat her, but dared not do it openly. With a smiling face he asked, "Little girl, where are you going?"

Little Red answered honestly, "I'm going to see my sick grandma, who lives at the far end of the woods."

The wolf hatched an evil plan. "Look," it said, "how fresh the strawberries are by the road. Why not pick some for Grandma?"

Little Red thought that made sense and went to pick berries. But the wolf raced to Grandma's house, hid Grandma away, put on her clothes and cap, and lay down in bed.

Soon after, Little Red arrived. "Grandma, what big ears you have!" "All the better to hear you with."

"What big eyes you have!" "All the better to see you with."

"What big hands you have!" "All the better to hold you with."

"Grandma, what a big mouth you have!" "All the better to eat you up!"

The wolf leapt at her. Luckily, a hunter passing by heard the noise, rushed in, and saved Little Red and Grandma.

Little Red learned her lesson: never trust a stranger's words again.

Little one, when you go out, listen to Mom and Dad and keep yourself safe. Goodnight."""),

'thumbelina': ("Thumbelina", """Once there was a woman who longed for a child. A kind witch gave her a seed, saying, "Plant it in a flowerpot, and you will get what you wish for."

The woman planted the seed and watered it. Soon a beautiful flower bloomed. In the center of the flower sat a tiny girl, no bigger than a thumb. People called her "Thumbelina."

The woman loved her dearly. She used a pretty plate as a little lake and flower petals as a boat. They lived happily and peacefully.

But one night, an ugly toad crept in, carried the sleeping Thumbelina away, and placed her on a lily pad in a pond.

The toad wanted Thumbelina for its daughter-in-law. The little fish learned of this, felt sorry for her, and together nibbled through the lily pad's stem, letting it drift away on the water.

Thumbelina rode the lily pad, drifting far, far away.

Along the way, she met many difficulties, but stayed brave and strong. When winter came, a kind field mouse took her in and let her live in its warm underground room.

Later, a tiny flower prince grew from a flower. He told Thumbelina of his love, and she happily agreed.

They went to the land of flowers, where blossoms bloomed everywhere and the sun shone bright. The flower prince gave her a pair of wings, so she could fly freely.

Thumbelina had at last found her own happy home.

This story teaches us that even a tiny body can hold great courage.

Little one, be brave and strong too. Goodnight."""),

'sima-guang': ("Sima Guang Breaks the Jar", """In the Northern Song Dynasty, there was a clever boy named Sima Guang. He loved reading from a young age and stayed calm in every situation.

One day, Sima Guang and his friends were playing in the courtyard. In the middle of the yard stood a big water jar, taller than the children, filled with water.

A naughty friend climbed onto the rim to play, slipped, and fell with a splash into the big jar.

The jar was tall and deep. The child struggled in the water, and seemed about to sink.

The other children were terrified. Some cried in fear, others ran to find a grown-up. But by the time an adult arrived, it might be too late.

Only Sima Guang did not panic. He looked around quickly, spotted a large stone on the ground, picked it up at once, and with all his might smashed it against the jar.

With a crash, a big hole broke in the jar, and the water gushed out.

The child who had fallen in was saved! He lay on the ground, gasping for breath.

When the grown-ups arrived, they all praised Sima Guang for his wit and courage.

The lesson is simple: a person cannot live without air. Let the water out, and the child is safe. Sima Guang did not panic in a crisis; he calmly thought of a way.

This story teaches us to stay calm and think clearly in an emergency.

Little one, the story is done. Sleep in peace. Goodnight."""),

'pangu': ("Pangu Separates Heaven and Earth", """Long, long ago, heaven and earth were not yet apart. The universe was like a giant egg, all in chaos.

Within that chaos slept a great giant named Pangu. He slept inside the egg for eighteen thousand years.

One day, Pangu woke up. Feeling the darkness and the stuffiness around him, he swung a divine axe with all his might.

With a rumble, the great egg split open. The light and clear parts rose slowly and became the sky; the heavy and murky parts sank slowly and became the earth.

Afraid that heaven and earth would join again, Pangu stood between them, his head holding up the sky and his feet planted on the earth. Each day the sky rose a foot higher and the earth grew a foot thicker, and Pangu grew along with them.

After another eighteen thousand years, the sky was very high, the earth very thick, and Pangu had grown into a giant who held up the heavens and stood on the earth.

At last, heaven and earth were stable. Exhausted, Pangu lay down gently, and his body became all things in the world: his breath became wind and clouds, his voice became thunder, his left eye the sun, his right eye the moon, his limbs the mountains and rivers, and his blood the flowing streams.

From then on, the world had light and life.

This story is about giving and creating.

Little one, heaven and earth are asleep now. Close your eyes too. Goodnight."""),

'houyi': ("Hou Yi Shoots the Suns", """Long ago, there were ten suns in the sky. They were ten brothers who took turns each day.

But one day, the ten suns grew playful and came out all at once.

What a disaster! The earth baked hot, the rivers dried up, the crops withered, and the people gasped for breath, hiding in caves and fearing to come out.

There was a brave archer named Hou Yi. Seeing the people suffer, he resolved to help them.

Hou Yi climbed a high mountain, drew his mighty bow, fitted a sharp arrow, and shot into the sky — twang, twang, twang!

He shot down nine suns, leaving only one to rise and set each day on schedule.

The earth gradually cooled. The rivers flowed again, and the crops sprouted anew. The people cheered and came out of the caves to live peaceful lives.

Hou Yi also rid the land of wild beasts, so the people could live and work in peace.

This story is about courage and taking responsibility.

The night is gentle, and the sun has gone to bed. Little one, it's time for you to sleep too. Goodnight."""),
}

PART2 = {
'kuaful': ("Kuafu Chases the Sun", """Long ago, there was a giant named Kuafu. He was very tall, amazingly strong, and could run faster than the wind.

At that time, the sun baked the earth, and the people were hot and thirsty. Life was very hard.

Seeing everyone suffer, Kuafu thought: I will catch the sun and make it obey the people.

So Kuafu set off with big strides, running toward the sun. He ran and ran, and grew more and more thirsty.

He drank the Yellow River dry, then the Wei River dry, yet still felt thirsty.

Kuafu kept chasing. He was about to catch the sun, but he was too tired and too thirsty to run any more.

He fell to the ground. His body became a great mountain, and his walking staff became a grove of peach trees.

That peach grove blooms and bears fruit every year, offering sweet peaches and cool shade to travelers.

Though Kuafu never caught the sun, his courage in caring for others lives on to this day.

This story is about perseverance and selfless giving.

Little one, the sun has set. Close your eyes and sleep. Goodnight."""),

'gonggong': ("Gonggong Strikes the Mountain", """Long, long ago, there was a water god named Gonggong. He ruled the rivers and seas and was extremely strong.

Gonggong had a quick temper and often quarreled with the fire god Zhurong.

One time, the two argued again, and the quarrel grew fierce until they fought. In a fit of anger, Gonggong crashed into Mount Buzhou in the west.

Now Mount Buzhou was one of the great pillars holding up the sky!

With a rumble, the mountain broke. The sky tilted toward the northwest, and the earth sank toward the southeast.

From then on, the sun, moon, and stars in the sky moved toward the northwest, and the rivers on earth flowed toward the southeast.

The weather changed too, and the world gained the alternation of day and night.

Later, the goddess Nüwa melted five-colored stones to mend the sky, and the earth was peaceful again.

This story tells us to stay calm in trouble and not act on impulse.

The night sky is quiet, little one. Sleep in peace. Goodnight."""),

'dayu': ("Da Yu Tames the Flood", """Long ago, a great flood covered the land. Water overflowed, drowning fields and houses, and people had to climb mountains to escape.

At first, a man named Gun tried to control the flood. He built dams of earth to block the water, but the flood was too great and could not be held back.

Gun's son was named Yu. He took up his father's unfinished task and resolved to tame the flood.

Yu studied the lay of the land carefully and understood: water must be guided away, not merely blocked.

So he led the people to dig channels and lead the flood to the sea. They cut through rock and opened up nine great rivers, working very hard.

Yu threw himself wholly into the work. Three times he passed his own door, and three times he did not go in to look.

After more than ten years of effort, the flood was finally tamed. The land came back to life, and the people returned home to peaceful days.

Everyone was grateful to Yu and called him "Da Yu," the Great Yu.

This story is about wisdom and putting others before oneself.

Little one, the water now flows quietly in its channels. Sleep in peace. Goodnight."""),

'nezha': ("Nezha Stirs the Sea", """Long ago, there was a little boy named Nezha. He was clever and brave, and had two treasures: the Mixed Heaven Silk and the Universe Ring.

One summer, the weather was hot, and Nezha went to play in the sea. He gave the silk a gentle shake in the water, and the dragon palace deep below began to sway.

The dragon king's crystal palace was thrown into turmoil. A yaksha came up to check and argued with Nezha.

Nezha was kind and had a strong sense of justice. Hearing that the dragon king bullied the people and forbade them to enter the water, he decided to stand up for them.

After some struggle, Nezha made the dragon king promise: no more troubling the people, so those by the sea could live in peace and fish freely.

The dragon king finally admitted his fault, and the sea grew calm again.

From then on, the people by the sea lived in peace, and all praised Nezha as a brave, good boy.

This story is about standing up for what is right and not fearing the powerful.

The sea is quiet now, little one. It's time to sleep. Goodnight."""),

'baxian': ("The Eight Immortals Cross the Sea", """Long ago, there were eight immortals, each with a special power. They were called the Eight Immortals.

One day, the eight met to drink together. In high spirits, they decided to cross the sea to go sightseeing.

Arriving at the shore and looking at the vast sea, Iron Crutch Li suggested, "Today, let each of us use our own power to cross the sea. What do you say?"

Everyone agreed.

Iron Crutch Li threw his gourd into the sea and sat on it, floating steadily. Han Zhongli spread his palm-leaf fan on the water and stepped onto it. Zhang Guolao rode backward on a paper donkey, crossing slowly. Lü Dongbin stood on his sword. He Xiangu sat on a lotus flower. Lan Caihe stepped onto a flower basket. Han Xiangzi played a jade flute. Cao Guojiu stood on jade tablets.

Each of the eight showed their own wonder, and together they crossed the sea in grand style.

This is the origin of the saying "The Eight Immortals cross the sea, each showing their own power."

This story teaches us: everyone has their own strengths. Believe in yourself.

The sea is calm, little one. Close your eyes and have sweet dreams. Goodnight."""),

'renshen': ("The Ginseng Baby", """Long ago, deep in the mountains lived an old herb digger.

One day, in the hills, the old man found a glowing ginseng plant. Just as he was about to dig it up, he heard a faint crying sound.

He followed the sound and saw a chubby little baby sitting on a rock, wiping away tears.

The baby said he was the ginseng baby of the mountains, and begged the old man not to dig up that plant, for it was his home.

The old man's heart softened. He put away his hoe and even shared his dry food with the baby.

From then on, the ginseng baby often came to talk with the old man and help him with chores. The old man, who lived alone, had found a companion.

One winter, the old man fell ill and had no money for medicine. The ginseng baby learned of it and quietly gathered herbs, placing them at the old man's door.

The old man's illness soon passed.

This story is about kindness and gratitude.

Little one, kind people always meet with warmth. Now sleep. Goodnight."""),

'luban': ("Lu Ban Learns His Craft", """Long ago, there was a young man named Lu Ban. He decided to go to Mount Zhongnan to learn from a master.

He traveled a very long way, over mountains and valleys, and at last found his teacher.

The teacher did not teach him the craft right away. Instead, he had Lu Ban sharpen an axe and a saw. Lu Ban sharpened them for seven days and seven nights, until blisters formed on his hands and the tools became razor sharp.

Then the teacher sent him into the mountains to cut trees. Lu Ban chopped for three days and three nights, felling countless trees.

Seeing that Lu Ban could endure hardship and work hard, the teacher finally taught him the real craft.

Lu Ban studied carefully and observed closely. Legend says that once, while climbing a mountain, his hand was cut by a toothed grass leaf. From this he got the idea for the saw.

Later, Lu Ban became a famous master craftsman. He built bridges and houses for the people and did many good deeds.

This story teaches us: to learn a skill, you must first be willing to work hard, and you must also think carefully.

Little one, you reap what you sow. Sleep in peace. Goodnight."""),

'afanti': ("The Stories of Afanti", """Long ago, there was a clever ordinary man named Afanti. He rode a little donkey from village to village, always standing up for the poor.

There was a greedy rich man who was always trying to take advantage of others.

One day, the rich man wanted a free meal from Afanti. "I'll give you a riddle," he said. "If you can't answer it, you must pay for this meal."

Afanti smiled. "Please go ahead."

The rich man asked, "How high is the sky?"

Afanti answered calmly, "As thick as the earth."

The rich man was stunned. "How can that be?"

Afanti said, "If you don't believe me, go and measure it."

The rich man had no reply, and had to treat Afanti to the meal.

Afanti used his wit to help the poor, and everyone loved him.

This story is about cleverness and humor.

Little one, think a little harder and you'll find a good answer. Now sleep. Goodnight."""),

'changfamei': ("The Girl with Long Hair", """Long ago, on a high mountain lived a girl with long, long black hair. Everyone called her "Long Hair."

The mountain was short of water. To get a drink, people had to climb over hills and valleys — it was very hard.

Long Hair discovered a clear spring, but a mountain demon guarded it. The demon threatened her: if she told anyone, she would be punished.

Long Hair was afraid, but seeing her neighbors suffer from thirst, she made up her mind to share the secret of the spring.

She cut off her long hair and hung it on a tree by the spring as a marker, then led the villagers to the water.

The demon was furious, but Long Hair did not back down.

The grateful villagers worked together, cutting through the rock and bringing in the clear spring water.

From then on, the mountain had water. The crops grew green and lush, and the people lived good lives.

This story is about courage and thinking of others.

The water murmurs along, little one. Sleep in peace. Goodnight."""),

'shigan': ("Shi Ganda", """Long ago, there was a brave young man named Shi Ganda. He was strong and upright, and loved helping his neighbors.

A demon often came to the village to cause trouble, frightening everyone into staying indoors.

Shi Ganda resolved to get rid of the demon and protect the villagers. Holding a big stone, he waited at the mouth of the demon's cave.

The demon came out, baring its claws. Shi Ganda was not afraid at all. He fought it with quick wit and at last drove it away.

To remember him, the villagers set up stone tablets carved with the words "Shi Ganda" at the village gate and by the road.

People believed the tablet could protect their homes and keep away evil, bringing peace. The custom continues to this day.

This story is about brave protection.

Little one, a brave heart holds light. Now sleep. Goodnight."""),

'hailibu': ("The Hunter Hailibu", """Long ago, there was a hunter named Hailibu. He was kind and always shared his game with the neighbors.

One day, Hailibu saved a little white snake. The snake was the dragon king's daughter, and to thank him, the dragon king gave him a magic gem.

This gem was wonderful: hold it in your mouth and you could understand the speech of animals. But the dragon king warned him: never tell others what you hear, or you will turn into stone.

A few years later, Hailibu heard the birds say: a great flood was coming, and the mountain would collapse.

He was shocked and hurried to urge the villagers to move away.

But no one understood why, and nobody would leave.

As the flood drew near, Hailibu made a painful choice and told the truth.

The moment the words were spoken, he truly turned into a stone.

The villagers moved away in tears and escaped the disaster. For generations, people remembered the hero who gave himself for others.

This story is about sacrificing oneself for others.

Little one, Hailibu was very brave. Be a kind person too. Goodnight."""),

'wangniangtan': ("The Beach That Watches for Mother", """Long ago, by a river lived a filial young man named Wen Peng. He and his mother depended on each other.

One year, a great drought came. The river dried up and the crops withered. To save the villagers, Wen Peng set out to find water.

After great hardship, he found a clear spring deep in the mountains. But the spring was sealed by a huge rock that took tremendous strength to move.

Wen Peng put forth all his strength and moved the rock. The water gushed out. But he himself, from the great effort, turned into a dragon in the river.

His mother chased to the riverbank and gazed in the direction her son had gone. Step by step she looked back, until she became a stretch of riverbank.

People called that bank "Wangniangtan," the Beach That Watches for Mother, and called Wen Peng a filial son.

This story is about filial piety and devotion.

Little one, always love and respect your mom and dad. Now sleep. Goodnight."""),

'zhuangjin': ("The Zhuang Brocade", """Long ago, there was a clever woman named Dabu. She was skilled at weaving beautiful Zhuang brocade.

One day, she wove a lovely brocade: it showed houses, fields, fruit trees, and gardens, as beautiful as a fairyland.

But a strong wind suddenly blew the brocade away, it was said, all the way to the Mountain of the Sun.

Dabu's three sons decided to find it. The eldest and second sons were afraid of hardship and gave up halfway.

The youngest son, Lere, was the most sensible. Fearless of difficulty, he crossed a mountain of fire and a great river, and at last reached the Mountain of the Sun.

The fairies there were touched by his sincerity. They returned the brocade and gave him a magic gem.

Lere came home and spread out the brocade. A miracle happened — the houses, fields, and fruit trees in the brocade all became real!

From then on, the family lived a happy life.

This story is about persistence and sincerity.

Little one, see things through to the end and you will be rewarded. Sleep. Goodnight."""),

'huashe': ("Drawing a Snake with Feet", """Long ago, a family in Chu held a sacrifice, leaving a pot of wine. The steward said, "There's not enough wine for everyone. Let's compete to draw a snake. Whoever finishes first drinks the wine."

Everyone agreed and began drawing snakes on the ground with sticks.

One man drew fastest and soon finished a snake. He reached for the wine, but seeing others still drawing, he said boastfully, "I can even add feet to my snake!"

So he held the wine in his left hand and drew feet with his right.

Before he finished the feet, another man had completed his snake. He snatched the wine and said, "Snakes have no feet. What have you drawn?"

The man froze, and never got to drink the wine.

This story teaches us not to do unnecessary things that spoil what we've done.

Little one, just right is best. Now sleep. Goodnight."""),

'yiner': ("Covering Your Ears While Stealing a Bell", """Long ago, a man saw a big bell hanging at his neighbor's gate, large and beautiful.

Greed rose in his heart. He wanted to steal it.

But the bell was too heavy to carry. He thought of a plan: smash it with a hammer and carry the pieces home one by one.

He swung the hammer at the bell. CRASH! The loud sound startled him.

In panic he thought: it's over, people will hear!

He quickly covered his ears. Why, the sound did seem softer!

He thought happily: if I can't hear it, no one else can.

So he smashed the bell at ease. But the sound carried far, and people came running and caught him.

This story teaches us that deceiving yourself is useless.

Little one, be honest. Don't do foolish things. Goodnight."""),

'zixiang': ("The Spear and the Shield", """Long ago, a man in the state of Chu sold spears and shields at the market.

He held up his shield and shouted, "My shield is the strongest! No weapon can pierce it!"

A crowd gathered. Then he held up his spear and boasted, "My spear is the sharpest! It can pierce any shield!"

At that, someone stepped forward and asked, "What if your spear strikes your shield?"

The seller opened his mouth but could say nothing. Red-faced, he packed up his stall and left.

You see, big claims cannot stand up to questions.

This story teaches us to be consistent in word and deed, not to contradict ourselves.

Little one, be honest and down-to-earth. Now sleep. Goodnight."""),

'jingdi': ("The Frog in the Well", """Long ago, a frog lived in an abandoned well.

One day, a sea turtle passed by. The frog said warmly, "Come and visit my home! It's wonderful here. I have this whole well of water to myself, I can swim however I like. How delightful!"

The turtle tried to step into the well, but found it a bit cramped, and drew back.

The turtle said to the frog, "Have you seen the ocean? The ocean is wide and deep, stretching beyond sight. In a flood it does not rise; in a drought it does not shrink. To live in the great ocean — that is real delight!"

The frog was dumbfounded, and realized how little he had seen.

This story teaches us: the world is vast. Don't be narrow-minded like the frog in the well. Open your eyes.

Little one, learn and ask more, and your horizons will grow. Sleep. Goodnight."""),

'nanyuan': ("Southward Goal, Northward Chariot", """Long ago, a man wanted to travel by chariot to the state of Chu. Chu was in the south, but he drove his chariot north.

Along the way, someone reminded him, "You're going to Chu, but you're heading the wrong way. You should go south."

The man said carelessly, "Don't worry, my horses run fast!"

The other said, "No matter how fast the horses, the wrong direction won't get you there."

He said, "I've brought plenty of travel money!"

The other said, "No matter how much money, the wrong direction won't get you there."

He added, "My driver is very skilled!"

The direction was completely wrong, so the better these advantages, the farther he went from Chu.

This story teaches us that direction matters above all. With the wrong direction, effort only takes you further away.

Little one, make sure of your direction before you set off. Goodnight."""),

'keshou': ("Two Children Debate the Sun", """Long ago, Confucius was traveling when he met two children arguing on the road.

One child said, "The sun is nearer to us at sunrise and farther at noon."

The other said, "No, the sun is farther at sunrise and nearer at noon."

The first child said, "At sunrise the sun is as big as a cart canopy, but at noon only as small as a plate. Things look smaller when far, so the sun is farther at noon."

The second child said, "At sunrise the sun is cool, but at noon it burns hot. Things feel hot when near, so the sun is nearer at noon."

The two argued until their faces were red, and asked Confucius to judge.

Confucius thought a moment and honestly admitted, "Even I cannot say for sure."

The children laughed. "Who says you know everything?"

This story teaches us to think independently, ask bold questions, and be honest about what we know.

Little one, keep your curiosity and you'll learn more and more. Goodnight."""),

'hulu': ("The Fox and the Grapes", """Long ago, a fox wandered in the forest, hungry and thirsty.

Suddenly, it saw clusters of purple grapes hanging on a trellis, plump and tempting.

The fox was delighted and leapt for them, but the trellis was too high and it could not reach.

It jumped and jumped, missing again and again, until it was puffing and panting — still no grapes.

At last, exhausted, the fox gave up. As it walked away, it comforted itself: "Hmph, these grapes must be sour anyway. I don't want them!"

Whether the grapes were sweet or not, it never got a taste.

This story teaches us that some people say a thing is bad just because they cannot have it — deceiving themselves.

Little one, bravely admit your shortcomings. Goodnight."""),

'wugui': ("The Tortoise and the Hare", """Long ago, the forest held a race between a hare and a tortoise.

The hare ran very fast and looked down on the tortoise.

The race began. The hare shot off like an arrow, leaving the tortoise far behind.

Halfway, the hare looked back and could not even see the tortoise. It thought: the tortoise is so slow, I'll take a little nap.

So the hare lay down in the shade and fell fast asleep.

The tortoise kept going, step by step, never stopping. It crawled and crawled, and at last passed the sleeping hare.

When the hare woke, the sun was nearly setting. It ran as hard as it could, but too late — the tortoise had reached the finish first.

All the animals cheered for the tortoise.

This story teaches us: pride comes before a fall, and persisted wins the day.

Little one, steady and honest work will bring you success too. Goodnight."""),

'yalv': ("The Crow Drinks Water", """Long ago, a crow was thirsty and searched everywhere for water.

It flew and flew, and at last saw a jug with water inside.

But there was not much water, and the mouth of the jug was small. The crow's beak could not reach it.

The crow fretted. Then it noticed many little stones nearby, and an idea struck it.

It picked up the stones one by one and dropped them into the jug.

More and more stones went in, and the water slowly rose.

At last the water reached the top, and the crow drank its fill, happy at last.

This story teaches us: when in trouble, don't panic. Think a little and you'll find a way.

Little one, you're a clever child who likes to think. Now sleep. Goodnight."""),

'langlai': ("The Boy Who Cried Wolf", """Long ago, there was a shepherd boy who tended sheep on the mountain alone each day, and felt it dull.

One day, he thought of a "fun" idea and shouted, "Wolf! Wolf!"

The farmers working below heard him and ran up the mountain with their hoes. But when they arrived, where was the wolf?

The boy laughed. "I fooled you!" The farmers shook their heads and went back down.

A few days later, he shouted again. The farmers ran up again — still no wolf.

This time they were truly angry.

Later one day, a wolf really came! The boy cried in terror, "Wolf! Help!"

But the people below thought he was tricking them again, and no one came.

This story teaches us: tell too many lies, and even the truth goes unheeded. Always be honest.

Little one, be an honest child. Goodnight."""),

'yiming': ("A Bird That Amazes at One Cry", """Long ago, after King Wei of Qi took the throne, he ignored affairs of state for three years, drinking and playing every day.

The ministers were worried, but no one dared speak plainly.

A minister named Chun Yukun was wise and humorous. He said to the king, "Your Majesty, a great bird has flown into our land and perched in your courtyard. For three years it has neither flown nor cried. Do you know what bird it is?"

King Wei understood and smiled. "That bird, if it does not fly, will soar to heaven when it does; if it does not cry, will amaze everyone when it does."

You see, King Wei had been quietly watching and gathering strength.

From then on, he set about reforming the government and working diligently. He summoned the district lords, rewarded and punished fairly, and sent troops to defend the realm.

The state of Qi grew strong, and no other dared look down on it.

This story teaches us: steady effort builds up, and those who work quietly will one day show their talent.

Little one, build up your skills and you too will amaze. Goodnight."""),

'zhishang': ("Talking Warfare on Paper", """Long ago, in the state of Zhao, there was a young man named Zhao Kuo. He was the son of the famous general Zhao She. He had read many books on war and could talk about strategy fluently.

Zhao Kuo often boasted that he was the greatest commander in the world. But his father Zhao She said, "War is a matter of life and death. Zhao Kuo takes the enemy lightly; someday he will ruin the state."

Later, the king of Zhao indeed put Zhao Kuo in command of the army.

Zhao Kuo only followed the books and talked warfare on paper, not knowing how to adapt. He rashly attacked, fell into an ambush, and lost an army of four hundred thousand.

Zhao Kuo himself died in battle.

This story teaches us: talk without practice, and rigid book learning, will not do. You must adapt to real circumstances.

Little one, knowledge is real skill only when you can use it. Sleep. Goodnight."""),

'simian': ("Songs of Chu on All Sides", """Long ago, during the contest between Chu and Han, Xiang Yu's Chu army was surrounded at Gaixia by Liu Bang's forces.

At night, songs of the Chu region drifted from all around the encirclement, soft and sorrowful.

Xiang Yu was startled. "Has the Han army taken all of Chu? Why so many Chu people singing?"

In truth, the Han army sang on purpose, to shake the morale of the Chu troops.

In grief, Xiang Yu bade farewell in his tent to his beloved Lady Yu, singing a song both stirring and sad.

The Chu army's morale crumbled, and the soldiers scattered. Xiang Yu was defeated at last.

The story became a saying for being surrounded by enemies on all sides, with no help in sight.

It teaches us: whoever wins the hearts of the people wins the world.

Little one, be friendly with those around you and you will never be lonely. Goodnight."""),

'sangu': ("Three Visits to the Thatched Cottage", """Long ago, Liu Bei heard of a wise man in Longzhong named Zhuge Liang, full of strategy.

Liu Bei resolved to invite him to help build a great cause.

He brought Guan Yu and Zhang Fei for a first visit, but Zhuge Liang was not at home.

On the second visit, he still missed him. Zhang Fei grew impatient, but Liu Bei said, "To seek a worthy person, you must be sincere. How can you be hasty?"

On the third visit, Liu Bei chose a good day and went in person. Zhuge Liang was taking a noon nap, so Liu Bei stood quietly at the door waiting until he awoke.

Deeply moved by Liu Bei's sincerity, Zhuge Liang at last agreed to serve him.

This is the origin of "Three Visits to the Thatched Cottage."

This story teaches us: to seek talent, you need sincerity. With true sincerity, even stone and metal are moved.

Little one, treat others sincerely and you'll make good friends. Goodnight."""),

'wangmei': ("Quenching Thirst by Thinking of Plums", """Long ago, Cao Cao led his army on a march. It was high summer, the heat was fierce, and the soldiers were tired and thirsty, unable to go on.

Cao Cao was anxious. He looked around; there was no water nearby.

An idea struck him. He told the soldiers, "Hold on a little longer! Ahead lies a great grove of plum trees, with plenty of sweet plums. When we get there, you can eat your fill!"

Hearing "plums," the soldiers' mouths watered at once, their spirits lifted, and their steps quickened.

Though the grove did not exist, the soldiers held on to that thought, marched out of the wilderness, and found water.

This story teaches us: in hard times, a kind word of encouragement can give people strength.

Little one, learn to cheer yourself on, and difficulties won't seem so frightening. Goodnight."""),

'caomu': ("Every Grass and Tree a Soldier", """Long ago, Fu Jian of Former Qin led a great army to attack Eastern Jin.

The two armies met at the Fei River. Fu Jian climbed a tower to observe and saw the Jin troops in neat ranks and high spirits.

His heart sank. Looking back, he mistook the grass and trees on distant hills for hidden soldiers, and was seized with panic.

Fu Jian said to his brother, "Those are strong foes too. How can we say the Jin army is small?"

In the end, the Former Qin army was utterly defeated and scattered.

This is the origin of "every grass and tree a soldier," describing someone so frightened that they suspect everything.

This story teaches us: stay calm in trouble and don't frighten yourself.

Little one, be brave. Even the dark isn't so scary. Now sleep. Goodnight."""),

'handan': ("Learning to Walk in Handan", """Long ago, a young man from Yan felt his walk was awkward.

Hearing that people in Handan of Zhao walked with great grace, he went there specially to learn.

He stood in the street, copying the people of Handan step by step. But the more he learned, the more awkward he became.

He forgot how he had walked before, and never mastered the new way.

In the end, he could not walk at all, and had to crawl back to Yan.

This story teaches us: blindly copying others makes you lose your own strengths.

Little one, being your true self is good enough. Now sleep. Goodnight."""),
}

PART3 = {
'saiong': ("The Old Man at the Border", """Long ago, by the frontier lived an old man known as Sai Weng.

One day, his horse ran off to the lands of the northern tribes. A neighbor came to comfort him, but the old man said, "This may not be a bad thing."

A few months later, that horse came back, bringing several fine horses with it. The neighbor came to congratulate him, but the old man said, "This may not be a good thing."

Later, the old man's son rode one of the horses and broke his leg. The neighbor came to comfort him again, and again the old man said, "This may not be a bad thing."

A year later, when war broke out and young men were drafted, most of them died in battle. But the old man's son, because of his lame leg, was spared and kept his life.

This story teaches us: good and bad can turn into each other. View gains and losses with a calm heart.

Little one, don't be sad when things don't go your way. Goodnight."""),

'beigong': ("The Snake in the Cup", """Long ago, a man went to a friend's house to drink wine.

He raised his cup when suddenly he saw a snake in it. He went cold with fear, but too embarrassed to refuse, he forced himself to drink it.

After he got home, he kept feeling a snake wriggling in his belly. He could not eat, could not sleep, and soon fell ill.

His friend had not seen him for a long time and asked why. Learning the reason, the friend went home and looked again and again. At last he found it: a bow hung on the wall, its colorful painting reflected in the wine cup, looking just like a snake.

The friend invited him again, seated him in the same place, and showed him. The man saw it and understood at once, and his illness vanished immediately.

This story teaches us that suspicious fears only frighten ourselves.

Little one, when something puzzles you, just ask and clear it up. Goodnight."""),

'xiongyou': ("A Bamboo Plan in the Breast", """Long ago, there was a painter named Wen Yuke who was especially good at painting bamboo.

To paint bamboo well, he planted all kinds of bamboo around his house and observed them carefully through the seasons: how shoots broke through the soil in spring, how leaves unfurled in summer, how the color changed in autumn, and how bamboo stood against the snow in winter.

In time, the image of bamboo was deeply printed in his heart. When he closed his eyes, bamboo appeared before him.

So whenever he painted bamboo, he needed no sketch. He wielded his brush and finished in one breath, and the bamboo seemed alive.

People praised him: "When he paints bamboo, he already has the bamboo in his breast."

This story teaches us: prepare well and know your plan in heart, and you can do things well.

Little one, prepare your lessons ahead and you'll be calm and ready. Goodnight."""),

'snowwhite': ("Snow White", """Long ago, there was a princess whose skin was white as snow, lips red as blood, and hair black as ebony. Everyone called her Snow White.

Her stepmother was a jealous queen with a narrow heart, who envied the princess's beauty and always wanted to be rid of her.

Snow White was forced to flee into the great forest. She walked a long way, hungry and tired, and at last found a little wooden house.

Inside were seven little beds and seven little bowls. The hungry princess ate a little of each, then lay on several small beds pushed together and fell asleep.

In the evening, the owners of the house — seven dwarfs — came home. To their surprise, someone had touched their things.

Seeing Snow White sleeping, the dwarfs grew fond of her and took her in.

When the queen learned the princess was alive, she disguised herself as an old woman selling apples, came to the house, and handed Snow White a rosy, sweet, poisoned apple.

The moment the princess bit into it, she fell to the ground and lay still.

The dwarfs sorrowfully placed her in a crystal coffin. Later, a passing prince saw the beautiful princess and fell deeply in love.

As the coffin was being carried, a jolt made the piece of apple stuck in her throat come out, and Snow White slowly opened her eyes.

She was alive again! Overjoyed, the prince asked her to marry him.

From then on, Snow White lived happily with the seven dwarfs and the prince.

This story teaches us: kind and pure hearts will at last overcome danger.

Little one, a kind heart matters most. Goodnight."""),

'sleeper': ("Sleeping Beauty", """Long ago, a king and queen had a beautiful baby princess named Aurora.

To celebrate, the king held a grand feast and invited twelve fairies — but forgot to invite the thirteenth.

The slighted fairy was furious. She cursed the princess: on her fifteenth birthday, she would prick her finger on a spindle and die.

Luckily, the twelfth fairy repaired the curse: the princess would not die, but would sleep for a hundred years.

The king ordered all spindles in the land destroyed, but one was missed.

On her fifteenth birthday, Aurora wandered through the castle and entered a small room, where an old woman was spinning. The curious princess picked up the spindle, and her finger was pricked at once.

The curse came true. The princess sank onto a bed and fell into a deep sleep.

The whole castle slept too: the king, the queen, the servants, the horses — even the fire stood still. Thorny vines grew up around the castle.

A hundred years later, a prince happened upon the place. He passed through the thorns, entered the castle, and saw the sleeping princess.

The prince gently kissed her. Aurora slowly opened her eyes and awoke!

Everything in the castle woke as well. The prince and princess held a grand wedding.

This story is about true love and waiting.

Little one, sweet dreams always wake. Sleep in peace. Goodnight."""),

'frog': ("The Frog Prince", """Long ago, a little princess loved nothing more than her golden ball, and often played by a well.

One day, the golden ball fell into the well. The princess cried in distress.

Just then, a frog poked its head from the water. "Princess, I can fetch your ball, but you must promise me: let me be your friend, to eat and sleep with you."

To get her ball back, the princess promised carelessly.

The frog fetched the ball, but the princess ran home hugging it, forgetting the frog completely.

At dinner, a "ribbit, ribbit" came from outside. The frog had come for the princess.

When the king learned of it, he said, "What you have promised, you must do."

So the princess let the frog in and ate with it.

Before bed, she set the frog in a corner. The frog said, "Kiss me." The princess hesitated, then gave it a gentle kiss.

Wonderfully, the frog turned into a handsome prince!

He had been under a spell, and only a princess's kiss could break it.

From then on, the prince and princess lived happily together.

This story teaches us: keep your promises, and kindness is rewarded.

Little one, do what you promise others. Goodnight."""),

'bremen': ("The Musicians of Bremen", """Long ago, there was a donkey who had grown old, and its owner no longer wanted it.

The donkey thought, "I can still sing!" It decided to go to Bremen to be a musician.

On the way, it met a dog, a cat, and a rooster — all driven out by their owners for being old.

The four companions hit it off and decided to go to Bremen together to form a band.

One evening, they came to a forest and saw a house with a light inside.

Peeking in, they saw several robbers counting money.

The four friends whispered and thought of a clever plan.

The donkey stood on a stool, the dog jumped onto the donkey's back, the cat climbed onto the dog's shoulder, and the rooster flew onto the cat's head. They sang all at once — braying, barking, meowing, crowing — a tremendous racket.

The robbers were terrified, thinking a monster had come, and ran for their lives.

The four companions went in, ate a fine meal, and settled in comfortably.

They never went to Bremen after all, for this had become their home.

This story teaches us: united, even the weak become strong.

Little one, work together with friends and no difficulty is feared. Goodnight."""),

'rapunzel': ("Rapunzel", """Long ago, a couple had no children. The husband learned that if his wife ate a certain plant called rapunzel, she would become pregnant.

The wife longed for rapunzel, so the husband stole some from a neighboring witch's garden.

When the witch found out, she demanded they give her the daughter once born.

The girl was born and named Rapunzel. The witch took her away and shut her in a tall tower.

Rapunzel grew into a beautiful young woman with long, long golden hair. Each day the witch climbed her hair to reach the tower.

One day a prince passed by, heard a lovely song from the tower, and was enchanted. He learned how the witch climbed and, when she was away, climbed up himself.

The prince and Rapunzel fell in love.

When the witch discovered the secret, she sent Rapunzel far away and blinded the prince.

The prince wandered the forest a long time, and at last found Rapunzel by following her song. Her tears fell on his eyes, and his sight returned.

They went back to the prince's kingdom and lived happily together.

This story is about steadfast love and reunion.

Little one, true love can overcome everything. Goodnight."""),

'hansel': ("Hansel and Gretel", """Long ago, there was a poor woodcutter with a son and a daughter — Hansel and Gretel.

One year, a famine came, and there was almost no food. The stepmother thought of a cruel plan: take the children into the forest and leave them to fend for themselves.

Hansel overheard and quietly gathered little pebbles.

The next day, the parents led the children deep into the forest and slipped away while they slept.

Hansel took out the pebbles and followed the stone path back home with his sister.

But there was still no food, and the parents left the children in the forest again. This time, Hansel had only a piece of bread.

The birds ate the breadcrumbs, and the two children were lost in the forest.

They walked a long way and saw a little house made of candy and cakes. The hungry children happily began to eat.

But the owner of the house was a witch. She shut Hansel in a cage, planning to fatten him up and eat him.

Gretel was clever. When the witch was not looking, she freed Hansel and pushed the witch into the oven.

The children found jewels in the house and went home delighted.

This story teaches us: in danger, be quick-witted and brave.

Little one, in danger, stay calm and think of a way. Goodnight."""),

'tailor': ("The Brave Little Tailor", """Long ago, there was a little tailor. One day he bought some cheese and sat in his shop eating a snack.

He swatted seven flies on his bread and said proudly, "I killed seven at one blow!"

Feeling very grand, he sewed a belt embroidered with "Seven at one blow" and set off to see the world.

On the road, he met a giant. Seeing the words on the belt, the giant thought the tailor was incredibly strong and felt a little afraid.

The giant tried to test him. He took the tailor into the forest and pointed to a great tree. "If you can pull this tree up by the roots, I'll believe in you."

The little tailor said cleverly, "That's easy?" He went behind the tree, tied a rope, and pulled it over, making the giant think he had pulled it up.

Then the giant asked him to move a rock and catch a wild boar, and each time the tailor used a trick.

The giant had to admit the tailor's wit and courage.

Later, with bravery and wisdom, the little tailor won the king's favor and even married the princess.

This story teaches us: wit beats brute strength.

Little one, think a little harder and even a small person can do great things. Goodnight."""),

'goose': ("The Golden Goose", """Long ago, a family had three sons. The youngest, named Dumpling, was kind and helpful.

One day, while chopping wood in the forest, he met a white-haired old man who asked for some bread and wine. Dumpling generously shared.

To thank him, the old man told him the secret of a magic tree and asked him to cut a branch.

Dumpling cut the branch. After walking a while, he found a golden goose in the tree's hollow. He picked it up and went to an inn for the night.

The innkeeper's greedy daughter tried to steal a feather from the goose, but her hand stuck fast and would not come loose.

The next day, Dumpling set off with the goose, the girl stuck behind him following. Then the cook stuck, the maid, the farmer — a whole line of people followed in a comical parade.

Later, the princess saw the long procession and could not help laughing out loud.

Seeing his daughter so happy at last, the king married her to Dumpling.

This story teaches us: kind people are rewarded.

Little one, help others and you will gain joy. Goodnight."""),

'pea': ("The Princess and the Pea", """Long ago, a prince wanted to find a real princess to marry.

He traveled the world and met many princesses, but could never be sure they were truly princesses.

One stormy night, a girl arrived at the city gate, soaked through, saying she was a princess.

The queen thought of a way to test her. She had a tiny pea placed on the bed in the guest room, then put twenty mattresses and twenty feather quilts on top of it.

The next morning, the queen asked, "How did you sleep?"

The girl answered, "Oh, terribly! There was something small in the bed that bruised me black and blue."

Hearing this, the queen was overjoyed: only a real princess could feel the pea through all those mattresses!

The prince had found his real princess at last, and they married happily.

The pea was placed in a museum as a reminder of the story.

This story is about sensitivity and sincerity.

Little one, being your true self is enough. Goodnight."""),

'nightingale': ("The Nightingale", """Long ago, in China there lived an emperor whose garden held a nightingale with a most beautiful song.

Hearing of it, the emperor had the nightingale brought to the palace. Its song moved the emperor to tears.

The emperor shut the nightingale in a golden cage and made it sing every day.

Later, the emperor of Japan sent a mechanical nightingale. This bird could sing only one tune, yet people were charmed by it and neglected the real nightingale.

The real nightingale took the chance to fly back to the forest.

Years later, the emperor lay dying, and longed to hear the nightingale's song once more.

He cried out, "Nightingale! Nightingale!"

Just then, the real nightingale flew in, perched at the window, and sang a moving song.

The song slowly made the emperor better, and he recovered miraculously.

The nightingale said, "I will live in the forest and sing for you. You only need to remember me."

This story is about sincerity and freedom.

Little one, freedom and a true heart are the most precious. Goodnight."""),

'tin-soldier': ("The Steadfast Tin Soldier", """Long ago, a boy received a box of tin soldiers. One of them had only one leg, but he stood straight and proud.

The soldier fell in love with a little paper dancer who stood on one leg gracefully.

One day, the soldier fell from the windowsill to the street. He had many adventures: carried away on a paper boat, swallowed by a big fish, and miraculously returned home.

Whatever danger he faced, the soldier stood firm and still, eyes fixed ahead.

At last, the soldier was thrown into the fire. He gazed at his beloved dancer, standing tall and unshaken.

The dancer was blown into the fire too, flying to the soldier's side. They became sparks and went out together.

Though the soldier was gone, his steadfast figure stayed in people's hearts forever.

This story is about firmness and devotion.

Little one, be a child with a strong will. Goodnight."""),

'hans': ("Silly Hans", """Long ago, a squire had three sons. The two elder ones were clever, but the youngest, Hans, was simple and honest. People called him "Silly Hans."

The king announced: whoever could answer three hard questions would marry the princess.

The two elder brothers went confidently, but nervous, they could not answer a single question.

Hans wanted to go too. His father laughed. "You're so silly, why go?"

Still, Hans set off on his old horse. Along the way he picked up a dead crow, an old wooden shoe, and a handful of mud,treasuring them.

At the test, before the stern examiners, Hans was not nervous at all. He told funny stories from the road and made everyone burst out laughing.

The examiner said, "These questions are too easy. Let's ask harder ones."

In the end, with his seemingly "silly" sincerity and humor, Hans answered everything correctly.

The king was delighted and gave him the princess.

This story teaches us: sincerity and cheerfulness are worth more than clever tricks.

Little one, being your true self is wonderful. Goodnight."""),

'oldman': ("The Old Man Was Never Wrong", """Long ago, in the countryside lived an old couple. They had an old horse and decided to trade it for something more useful.

The old woman said to the old man, "I trust you. Whatever you do will be right."

So the old man set off leading the horse.

He first traded it for a cow, then the cow for a sheep, the sheep for a goose, the goose for a hen, and at last the hen for a sack of rotten apples.

Along the way, with every trade he felt he had gained, for the things grew smaller yet more amusing.

Two Englishmen heard of it and bet that he would surely be scolded by his wife when he got home.

To their surprise, when the old woman heard her husband's "glorious" tale, she praised him happily. "Wonderful! Now we can finally have apple pie!"

The Englishmen lost the bet and said, "What a enviable attitude this old couple has."

This story teaches us: optimism and trust fill life with sunshine.

Little one, optimistic people are the happiest. Goodnight."""),

'daisy': ("The Little Daisy", """Long ago, in a meadow grew a little daisy.

It was content, opening to the sun each day, listening to the lark sing, and feeling life was wonderful.

One day, the gardener planted many rare flowers there: tulips, roses, and peonies. They were very proud and looked down on the little daisy.

The daisy still bloomed humbly, envying no one.

Later, a girl came to the garden, picked a daisy, gently kissed it, took it home, and put it in a vase.

At night, the proud rare flowers were all picked, while only the daisy remained, tenderly cherished by the girl.

The daisy felt a happiness it had never known.

This story teaches us: humility and kindness are more lovable than pride.

Little one, be a humble and polite child. Goodnight."""),

'caochong': ("Cao Chong Weighs the Elephant", """Long ago, someone gave Cao Cao an elephant. It was very tall and big, and everyone wondered how much it weighed.

Cao Cao asked his ministers, "Who can weigh the elephant?"

One said, "Build the biggest scale." Another said, "Cut the elephant into pieces and weigh them." No idea seemed sound.

Just then, Cao Cao's young son Cao Chong stepped forward. "I have a way," he said.

Cao Chong had the elephant led onto a large boat. As the boat sank, he drew a line on its side along the water level.

Then he led the elephant off and loaded stones onto the boat until the water rose to the line again.

Finally, they weighed the stones basket by basket and added them up — that was the elephant's weight.

All who heard praised Cao Chong's cleverness.

This story teaches us: when in trouble, think from a new angle and you'll find a good solution.

Little one, you can be as clever as Cao Chong. Goodnight."""),

'kongrong': ("Kong Rong Gives Away the Pears", """Long ago, there was a boy named Kong Rong. He had six brothers and was the sixth child.

One day, his father's friend sent a basket of pears, golden and plump, sweet and tempting.

The father told the children to pick their own pears. The elder brothers let Kong Rong choose first, and everyone expected him to take the biggest.

To their surprise, Kong Rong picked the smallest pear.

His father was puzzled. "Why the smallest?"

Kong Rong answered, "I am young, so I should eat the small one and leave the big ones for my elder brothers."

The father asked again, "Your younger brother is smaller than you. Why not leave the small one for him?"

Kong Rong said, "He is younger than me, and I am the elder brother, so I should yield to him."

The father praised Kong Rong again and again for being so sensible.

This story is about modesty and courtesy.

Little one, a child who knows how to yield is the most lovable. Goodnight."""),

'zaobi': ("Reading by a Hole in the Wall", """Long ago, there was a boy named Kuang Heng who loved reading dearly.

But his family was poor. He could not afford books or lamp oil. He had to work in the fields by day and could only read at night.

With no lamp, how could he read?

Kuang Heng noticed that his neighbor's lamp light came through a crack in the wall.

An idea struck him. He chiseled a small hole in the wall to let the neighbor's light through.

From then on, Kuang Heng read by that faint light every night, holding his book and reading on and on.

He borrowed others' books, copying as he read, working very hard.

Over time, Kuang Heng read many books and became a learned man.

This story is about diligence in study.

Little one, however hard your circumstances, effort can bring you success. Goodnight."""),

'woxin': ("Sleeping on Brushwood, Tasting Gall", """Long ago, the state of Yue fought Wu and lost. King Goujian of Yue was captured.

Goujian did not lose heart. He bore humiliation with patience, outwardly obedient to the king of Wu, and at last won his freedom.

Back in Yue, Goujian resolved to avenge the defeat and revive his state.

To remind himself of the shame, he slept on brushwood and hung a bitter gall in his room, tasting its bitterness before every meal.

He farmed the land himself, shared hardships with his people, and urged them to develop farming and train the army.

After years of hard struggle, Yue grew stronger and stronger.

At last, Yue defeated Wu and washed away the shame.

This story teaches us: failure is not frightening. With determined effort, you can succeed at last.

Little one, don't be discouraged by setbacks. Keep going! Goodnight."""),

'fujing': ("Carrying Brambles to Ask Forgiveness", """Long ago, in the state of Zhao lived two great men: the scholar Lin Xiangru and the general Lian Po.

Lin Xiangru was made a high official for his service, ranking above Lian Po.

Lian Po was bitter and looked for chances to embarrass Lin Xiangru.

Learning this, Lin Xiangru always avoided Lian Po, even feigning illness at court rather than compete for position.

Someone asked why he feared Lian Po. He said, "I do not fear even the king of Qin. Why would I fear General Lian? I only worry that discord between general and minister would harm the state."

When Lian Po heard this, he was deeply ashamed. He took off his armor, carried brambles on his back, and went in person to Lin Xiangru's home to ask forgiveness.

Lin Xiangru welcomed him warmly, and the two became good friends, working together for the state.

This story is about putting the bigger picture first and correcting mistakes.

Little one, admitting your faults is a virtue. Goodnight."""),

'mengmu': ("Mencius's Mother Moves Three Times", """Long ago, there was a great mother whose son was named Mencius.

At first, the family lived near a graveyard. Mencius and his friends played at funerals, weeping and wailing. His mother felt it was no place to raise a child, so she moved.

The second home was near a market. Mencius played at being a merchant, haggling over prices. His mother still felt it was wrong, and moved again.

The third home was near a school. Each day Mencius watched the students bow and read, and he began to copy their manners and recite too.

His mother said happily, "This is the right place for my child!"

From then on, Mencius studied hard in a good environment and became a great thinker.

This story is about how environment shapes a person.

Little one, stay with those who love learning and you will improve too. Goodnight."""),

'wenyan': ("Wen Yanbo Gets the Ball", """Long ago, there was a boy named Wen Yanbo.

One day, he and his friends were playing ball in the courtyard. In the middle of their fun, the ball fell into a hole in a big tree.

The hole was deep and narrow. Hands could not reach in, and sticks could not touch it.

The children were at their wits' end.

Wen Yanbo thought a moment, ran home, fetched a basin of water, and poured it into the hole.

The ball floated up! Everyone cheered.

You see, the ball is lighter than water. When water filled the hole, the ball naturally rose.

When the grown-ups heard, they all praised Wen Yanbo for his cleverness.

This story teaches us: think hard and solve problems with wisdom.

Little one, you can think of good solutions too. Goodnight."""),

'simaqian': ("Sima Qian Writes the Records", """Long ago, there was a historian named Sima Qian. He was determined to write a book recording history.

To write it well, he read every historical record he could find, traveled to famous mountains and rivers, visited ancient sites, and collected folk tales.

Sadly, because he spoke up for another, he suffered a cruel punishment.

In adversity, Sima Qian was in great pain, but he never gave up. He remembered his father's dying wish, bore humiliation, and kept writing.

He spent over ten years and at last completed a great work — the Records of the Grand Historian.

It records history from ancient times to the Han Dynasty and is praised as a masterpiece of history.

This story is about perseverance and holding fast to a dream.

Little one, hold on to your dreams and you surely can. Goodnight."""),

'threepigs': ("The Three Little Pigs", """Long ago, three little pigs grew up and set out to build their own houses.

The eldest pig wanted an easy life. He built a house of straw in no time, then went off to play.

The second pig built a house of wood, also quickly, and went off to play too.

The youngest pig was the most careful. She spent a long time building a sturdy house, brick by brick.

One day, the big bad wolf came. At the straw house, he blew hard — whoosh! — and the house fell. The eldest pig fled to the second's house.

At the wooden house, the wolf crashed against it, and it collapsed too. The two pigs fled to the youngest's brick house.

The wolf blew and crashed at the brick house, but it did not budge.

At last, the wolf ran away, and the three pigs lived safely in the sturdy house.

This story teaches us: do things carefully and solidly, never cut corners.

Little one, steady and honest work is the most reliable. Goodnight."""),

'goldilocks': ("Goldilocks and the Three Bears", """Long ago, in the forest lived three bears: Father Bear, Mother Bear, and Baby Bear.

One morning, they went out for a walk.

Just then, a little girl with golden hair passed by and curiously went into their house.

On the table were three bowls of porridge. She tasted them: this too hot, that too cold, the third just right — and she ate it all up.

There were three chairs. She sat in one — too hard; another — too soft; the third was just right, but crack! it broke under her.

In the bedroom were three beds. She lay on one — too high; another — too low; the third was just right, and she soon fell asleep.

The three bears came home and found things disturbed. Just then, Baby Bear spotted the girl in his bed.

She woke with a start, leapt up in fright, and ran out of the house as fast as she could.

This story is about respecting others' belongings.

Little one, don't touch others' things without asking. Be polite. Goodnight."""),

'jack': ("Jack and the Beanstalk", """Long ago, an orphan named Jack lived with his mother, and they were very poor.

One day, Jack took their cow to market and sold it for a handful of magic beans.

His mother was furious and threw the beans out the window.

That night, the beans sprouted! The stalk grew and grew, all the way up to the sky.

Curious, Jack climbed the stalk and came to a magical castle.

A giant lived in the castle. Jack hid cleverly and discovered the giant had a hen that laid golden eggs and a harp that sang.

While the giant slept, Jack grabbed the golden hen and the harp and climbed down the stalk.

The giant woke, saw him, and chased after him. Jack scrambled home, and his mother quickly fetched an axe and chopped the stalk.

The giant fell and never climbed up again.

Jack and his mother lived a rich life thanks to the golden hen.

This story is about wit and courage.

Little one, brave children have good fortune. Goodnight."""),

'aladdin': ("Aladdin's Magic Lamp", """Long ago, there was a poor young man named Aladdin.

One day, a magician found him and offered to take him to a cave to fetch treasure.

In the cave, Aladdin found a magic lamp. The magician asked him to hand it out, but Aladdin grew suspicious and refused.

Furious, the magician trapped Aladdin in the cave.

Aladdin idly rubbed the lamp, and suddenly a huge genie appeared. "Master, what is your wish?"

Aladdin wished to be home, and he was.

Later, Aladdin fell in love with a princess. With the lamp's power, he won her heart, and they lived happily together.

The wicked magician at last received his just punishment.

This story teaches us: kindness and wit can overcome evil.

Little one, be a kind and brave child. Goodnight."""),

'ali-baba': ("Ali Baba and the Forty Thieves", """Long ago, there was a poor woodcutter named Ali Baba.

One day in the forest, he saw a band of robbers hide their stolen treasure in a cave, saying a spell: "Open, sesame!" And the cave door opened.

After they left, Ali Baba tried the spell, and the cave opened indeed. Inside were heaps of gold and silver.

Ali Baba took only a little, enough for his family to live on.

His brother Cassim was greedy and went to the cave to take all the treasure. But the robbers found him and he lost his life.

The robbers tracked Ali Baba's home, intending to kill him.

The loyal maid Morgiana was clever and brave. She devised a plan to destroy the robbers and saved the family.

Ali Baba lived a peaceful life through honesty and moderation.

This story teaches us: contentment and wit bring safety.

Little one, don't be greedy. Be content and happy. Goodnight."""),
}

def build():
    merged = {}
    merged.update(PART1)
    merged.update(PART2)
    merged.update(PART3)
    return merged

if __name__ == '__main__':
    print('Part1:', len(PART1), 'Part2:', len(PART2), 'Part3:', len(PART3), '总计:', len(build()))
