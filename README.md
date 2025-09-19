# random notes don't read

let's see paul allen's card

tailwind card
too bad it's premium! let's copy from
https://tailwindcss.com/docs/styling-with-utility-classes#overview
why no wrap, supp things, then add flex-wrap

You can patch the whole page by sending down a html tag, or just update head by sending a head tag. You also do not need an id on html head or body because those elements are already unique

but if you know tailwind!
daisy ui (let me suffer for you)
better but you still have to use tailwind
basecoat (none of the react)
almost there
basecoat2 3

pico
finally article!
big carjack but a style (the pico style)
beer css
do not hijack my main! but solid
bootstrap
we like
shoelace
wc we like but where my background
gold
transform3d
hover / mouse follow
corners? same radius spot.

puis js sans js
basecoat sûr

puis leg ovh
puis legires fr























puis juice de thomas


PIERCE & PIERCE
MERGERS AND AQUISITIONS

PAUL ALLEN
VICE PRESIDENT

358 EXCHANGE PLACE NEW YORK, N.Y. 10099
FAX 212 555 6390 TELEX 10 4534


ill give my description of plugins so we're all on the same page

there are 3 types of plugins: `action`, `attribute`, and `watcher`. they are distinct by when they are applied.

action plugins are applied when the action is called via the `actions` object like `actions.<name>(...)` or inside of an expression like `@<name>(...)`.

attribute plugins are applied when an attribute matching the plugin's name is added to the dom or the value of the attribute is modified e.g. `data-on-load` just runs an expression, so whenever `data-on-load` is added to the dom the expression is ran and whenever you modify the value of `data-on-load` like changing `data-on-load="console.log(0)"` to `data-on-load="console.log(1)"` the expression is ran. changing `data-on-load` to `data-on-load__delay.1s` isn't really modifying the original `data-on-load` attribute, its removing the original `data-on-load` and adding a new attribute with the name `data-on-load__delay.1s`. the order in which attribute plugins are applied is based on document order, so the order they appear by reading the dom top to bottom, left to right. the same applies to when you modify the dom, if the modifications were made in the same task the `MutationObserver` will batch the changes which is then iterated over in document order.

watcher plugins are applied when the `datastar-fetch` event is fired and `evt.detail.type` matches the plugin's name. this can be via sse sending down `event: <name>` or manually firing the `datastar-fetch` event or in the case of `PatchElements` and `PatchSignals` by sending down html or js, or json respectively (which is special cased inside of the fetch plugins).

je veux faire aussi...
mettre le site en details? moche
faire mon youtube? videos + sujets abordés + commentaires
remettre gold?
pas très efficace
starnic un peu mieux

gf gold full (fs pas mal)
go gold overlay (z index ou pas)
position fixed et inset 50%

gc gz gs
gg x2 ou 4
container bof, je peux clamp
fs pk pas min-h ? pour pouvoir overflow?
go et... gw ?
gp gm gt

gw devrait être max-width

1 reset
1 default
3 screen / gf go gw
3 layouts / gc gs gz 
3 grids / gg* gg*v gg*d
3 utilities / gp gm gt