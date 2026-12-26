// Word Hunt's 100 puzzles, ten worlds of ten. Every word is used once in the whole game.
// "cat🐱" has a picture; a plain word is said aloud and picked from written words. The fifth word gives up its spot when a missed word is due back.
// Pictures must be from Unicode 11 or older, or old iPads (iOS 12) show an empty box. tools/check.cjs checks all of this.
window.WORLDS=[
['Rainbow Meadow',`
My day: sun☀️ bed🛏️ cup☕ the see
Pets: cat🐱 dog🐶 my run pet
Farm: pig🐷 hen🐔 big and mud
Bugs: bug🐛 ant🐜 can up you
Bath: tub🛁 wet hot in me
Hats: hat🎩 cap🧢 red🔴 is on
Go go: bus🚌 van🚐 jet✈️ go we
Snack: nut🥜 egg🥚 yum eat ham
Woods: fox🦊 bat🦇 he log den
Play: fun hop ski⛷️ it not`],
['Fairy Garden',`
Bedtime: nap😴 hug🤗 dad👨 mom👩 good
School: pen🖊️ map🗺️ say sit ten🔟
Body: lip👄 leg🦵 arm💪 his her
Cook: pan🍳 pot🍲 mix lid of
Barn: cow🐮 ram🐏 are hay all
Fix it: box📦 tag🏷️ fix do cut
Web: web🕸️ rat🐀 hid she got
Feelings: sad😢 mad😠 was yes no
Keys: car🚗 key🔑 one get bit
Treats: pie🥧 six6️⃣ have let zip`],
['Mermaid Beach',`
Sea: fish🐟 ship🚢 look shell🐚 with
Pond: duck🦆 frog🐸 this quack wish
Dress up: sock🧦 dress👗 that ring💍 shop
Lunch: milk🥛 salt🧂 they chop much
Clock: clock⏰ bell🔔 what tick when
Build: brick🧱 lock🔒 kick then rock
Splash: bath🛀 said wash rush moth
Sew: pin📌 thread🧵 come land soft
King: king🤴 song🎵 give wing long
Drum: drum🥁 ball⚽ will hill tell`],
['Starry Night',`
Sky: star⭐ moon🌙 from dark sky
Camp: tent⛺ flag🚩 went camp stick
Snow: snow❄️ sled🛷 cold melt skip
Swim: crab🦀 swim🏊 there sand pond
Grow: plant🌱 grass were stem bud
Trucks: truck🚚 stop🛑 fast who spin
Hands: hand✋ clap👏 help left best
Gifts: gift🎁 mask🎭 want jump must
Books: book📖 crayon🖍️ ask next spell
Storm: storm⛈️ wind our drip blast`],
['Candy Land',`
Cake: cake🎂 plate🍽️ make like bake
Bikes: bike🚲 home🏠 ride wide bump
Games: game🎮 dice🎲 five🖐️ here take
Waves: wave🌊 whale🐳 came time shine
Roses: rose🌹 hole🕳️ gave hope vine
Smile: smile😀 nose👃 some made hide
Snake: snake🐍 bone🦴 could cave safe
Phone: phone☎️ globe🌍 note📝 these woke
Fire: fire🔥 more smoke stone rope
Skate: skate⛸️ race🏁 use cute tune`],
['Magic Forest',`
Trees: tree🌳 leaf🍃 green need seed
Bees: bee🐝 queen👸 sweet feel hum
Sheep: sheep🐑 feet👣 keep deep weed
Rain: rain🌧️ snail🐌 paint🎨 wait tail
Trains: train🚂 mail✉️ play again day
Boats: boat⛵ goat🐐 coat🧥 road🛣️ float
Tea: tea🍵 peach🍑 meat🥩 clean read
Beach: beach🏖️ dream speak teach seal
Bread: soap🧼 bread🍞 head ready lead
Cheese: cheese🧀 wheel🎡 three3️⃣ week free`],
['Unicorn Castle',`
Horse: corn🌽 horse🐴 farm barn yard
Birds: bird🐦 shirt👕 girl👧 first dirt
Shark: shark🦈 park hard sharp far
Dinner: fork🍴 spoon🥄 short before story
Crown: crown👑 clown🤡 how brown now
House: house🏡 mouse🐭 loud round out
Clouds: cloud☁️ found sound about count
Flowers: owl🦉 flower🌼 down town gown
Nurse: nurse👩‍⚕️ purse👛 hurt over burn
Tiger: tiger🐯 spider🕷️ water🚰 after under`],
['Moon Base',`
Rocket: rocket🚀 soon zoom room fly
Zoo: panda🐼 lion🦁 zebra🦓 monkey🐵 zoo
Boots: boot👢 foot🦶 cook👩‍🍳 took wood
Night: night🌃 light💡 right high flash
Toys: bear🧸 kid👦 robot🤖 shelf point
Money: money💰 coin join voice spend
Baby: baby👶 candy🍬 funny very happy
Bunny: bunny🐰 carrot🥕 silly hungry jelly
Hawk: hawk🦅 paw🐾 draw straw yawn
Party: party🎉 balloon🎈 cookie🍪 sunny bring`],
['Butterfly Hills',`
Rainbow: rainbow🌈 sunset🌇 outside into upon
Food: cupcake🧁 popcorn🍿 pizza🍕 apple🍎 dinner
Garden: ladybug🐞 dragon🐉 cactus🌵 garden little
Sports: baseball⚾ football🏈 catch throw team
Winter: snowman⛄ mitten🧤 winter freeze jacket
Trip: airplane🛫 taxi🚕 ticket🎫 travel pilot
Music: guitar🎸 piano🎹 trumpet🎺 dance💃 music
Fruit: banana🍌 grape🍇 lemon🍋 cherry🍒 juice
Animals: turtle🐢 lizard🦎 penguin🐧 animal slow
Magic: fairy🧚 unicorn🦄 castle🏰 magic wand`],
['Rainbow Palace',`
Family: family👪 because people sister brother
Class: teacher👩‍🏫 pencil✏️ school🏫 friend learn
Heart: heart❤️ brave every better gentle
Space: alien👽 comet☄️ planet earth world
Photos: picture🖼️ camera📷 laugh😂 always think
Safari: elephant🐘 giraffe🦒 camel🐫 large tall
Rooms: door🚪 broom🧹 window kitchen open
Weather: umbrella☂️ thunder⚡ puddle weather cloudy
Pirates: diamond💎 anchor⚓ island🏝️ pirate treasure
Finish: medal🏅 ribbon🎀 finish proud reader`]
].map(([name,list])=>({name,puzzles:list.trim().split('\n').map(l=>{const[title,w]=l.split(': ');return{title,words:w.split(' ').map(x=>{const t=x.match(/^[a-z]+/)[0];return{t,pic:x.slice(t.length)}})}})}));
