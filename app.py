from sanic import Sanic
from datastar_py import ServerSentEventGenerator as SSE
from datastar_py.sanic import datastar_response, read_signals


app = Sanic(__name__)
app.static('/static/', './static/')
app.static('/', './index.html', name="index")


@app.post("/style")
@datastar_response
async def load(request):
    data = await read_signals(request)
    print(data['style'])
    match data['style']:
        case 'tailwind':
            html = '''
<div id="card" class="card mx-auto flex max-w-sm items-center gap-x-4 rounded-xl bg-white p-6 shadow-lg outline outline-black/5 dark:bg-slate-800 dark:shadow-none dark:-outline-offset-1 dark:outline-white/10">
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    <header>
        <h2>PIERCE & PIERCE</h2>
        <p>MERGERS AND AQUISITIONS</p>
    </header>
    <section>
        <h2>PAUL ALLEN</h2>
        <p>VICE PRESIDENT</p>
    </section>
    <footer>
        <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
        <p>FAX 212 555 6390 TELEX 10 4534</p>
    </footer>
</div>
'''
        case 'yugi':
            html = '''
<div id="card" class="gc" data-signals-trap=0 data-on-click="$trap = !$trap">
    <img data-show="!$trap" src="/static/img/yugi.jpg">
    <img data-show="$trap" src="/static/img/trap.gif">
</div>
'''
        case 'daisyui':
            html = '''
<div id="card" class="card card-xl shadow-sm">
    <link href="https://cdn.jsdelivr.net/npm/daisyui@5" rel="stylesheet" type="text/css" />
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    <div class="card-body">
        <header class="card-title">
            <h2>PIERCE & PIERCE</h2>
            <p>MERGERS AND AQUISITIONS</p>
        </header>
        <section>
            <h2>PAUL ALLEN</h2>
            <p>VICE PRESIDENT</p>
        </section>
        <footer>
            <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
            <p>FAX 212 555 6390 TELEX 10 4534</p>
        </footer>
    </div>
</div>
'''
        case 'basecoat':
            html = '''
<div id="card" class="card">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/basecoat-css@0.3.2/dist/basecoat.cdn.min.css">
    <header>
        <h2>PIERCE & PIERCE</h2>
        <p>MERGERS AND AQUISITIONS</p>
    </header>
    <section>
        <h2>PAUL ALLEN</h2>
        <p>VICE PRESIDENT</p>
    </section>
    <footer>
        <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
        <p>FAX 212 555 6390 TELEX 10 4534</p>
    </footer>
</div>
'''
        case 'basecoat2':
            html = '''
<div id="card" class="card">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/basecoat-css@0.3.2/dist/basecoat.cdn.min.css">
    <div id="demo-dropdown-menu" class="dropdown-menu" data-signals-open=0 data-on-click="$open=!$open" data-on-click__outside="$open=0">
        <button data-on-click="$open=1" type="button" id="demo-dropdown-menu-trigger" aria-haspopup="menu" aria-controls="demo-dropdown-menu-menu" aria-expanded="false" class="btn-outline">Open</button>
        <div data-show="$open" id="demo-dropdown-menu-popover" data-popover class="min-w-56">
            <div role="menu" id="demo-dropdown-menu-menu" aria-labelledby="demo-dropdown-menu-trigger">
                <div role="group" aria-labelledby="account-options">
                    <div role="heading" id="account-options">My Account</div>
                    <div role="menuitem">
                        Profile
                        <span class="text-muted-foreground ml-auto text-xs tracking-widest">⇧⌘P</span>
                    </div>
                    <div role="menuitem">
                        Billing
                        <span class="text-muted-foreground ml-auto text-xs tracking-widest">⌘B</span>
                    </div>
                    <div role="menuitem">
                        Settings
                        <span class="text-muted-foreground ml-auto text-xs tracking-widest">⌘S</span>
                    </div>
                    <div role="menuitem">
                        Keyboard shortcuts
                        <span class="text-muted-foreground ml-auto text-xs tracking-widest">⌘K</span>
                    </div>
                </div>
                <hr role="separator" />
                <div role="menuitem">GitHub</div>
                <div role="menuitem">Support</div>
                <div role="menuitem" aria-disabled="true">API</div>
                <hr role="separator" />
                <div role="menuitem">
                    Logout
                    <span class="text-muted-foreground ml-auto text-xs tracking-widest">⇧⌘P</span>
                </div>
            </div>
        </div>
    </div>
</div>
'''
        case 'pico':
            html = '''
<article id="card" class="card">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
    <header>
        <h2>PIERCE & PIERCE</h2>
        <p>MERGERS AND AQUISITIONS</p>
    </header>
    <section data-theme="light">
        <h2>PAUL ALLEN</h2>
        <p>VICE PRESIDENT</p>
    </section>
    <footer>
        <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
        <p>FAX 212 555 6390 TELEX 10 4534</p>
    </footer>
</article>
'''
        case 'beer':
            html = '''
<article id="card" class="card">
    <link href="https://cdn.jsdelivr.net/npm/beercss@3.12.0/dist/cdn/beer.min.css" rel="stylesheet">
    <header>
        <h2>PIERCE & PIERCE</h2>
        <p>MERGERS AND AQUISITIONS</p>
    </header>
    <section>
        <h2>PAUL ALLEN</h2>
        <p>VICE PRESIDENT</p>
    </section>
    <footer>
        <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
        <p>FAX 212 555 6390 TELEX 10 4534</p>
    </footer>
</article>
'''
        case 'bootstrap':
            html = '''
<div id="card" class="card">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">
    <header class="card-body">
        <h2>PIERCE & PIERCE</h2>
        <p>MERGERS AND AQUISITIONS</p>
    </header>
    <section class="card-body">
        <h2>PAUL ALLEN</h2>
        <p>VICE PRESIDENT</p>
    </section>
    <footer class="card-body">
        <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
        <p>FAX 212 555 6390 TELEX 10 4534</p>
    </footer>
</div>
'''
        case 'shoelace':
            html = '''
<sl-card id="card" class="card-header card-footer">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@2.20.1/cdn/themes/light.css" />
    <script type="module" src="https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@2.20.1/cdn/shoelace-autoloader.js"></script>
    <header slot="header">
        <h2>PIERCE & PIERCE</h2>
        <p>MERGERS AND AQUISITIONS</p>
    </header>
    <section>
        <h2>PAUL ALLEN</h2>
        <p>VICE PRESIDENT</p>
    </section>
    <footer slot="footer">
        <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
        <p>FAX 212 555 6390 TELEX 10 4534</p>
    </footer>
</sl-card>
'''
        case 'gold':
            html = '''
<div id="card" class="gold-card">
    <link rel="stylesheet" href="/static/css/card.css">
    <div class="gz" data-signals-r=0 data-on-interval__duration.12ms="$r += 1; $r %= 360">
        <div class="card-front gz" data-style="{transform: 'rotateY(' + $r + 'deg)', opacity: $r < 90 || $r > 270 ? 1 : 0}">
            <div>
                <header class="gm-m">
                    <h2>PIERCE & PIERCE</h2>
                    <p>MERGERS AND AQUISITIONS</p>
                </header>
                <section>
                    <h2>PAUL ALLEN</h2>
                    <p>VICE PRESIDENT</p>
                </section>
                <footer class="gm-m">
                    <p>358 EXCHANGE PLACE NEW YORK, N.Y. 10099</p>
                    <p>FAX 212 555 6390 TELEX 10 4534</p>
                </footer>
            </div>
            <svg xmlns='http://www.w3.org/2000/svg'>
                <filter id='noiseFilter'>
                    <feTurbulence 
                    type='fractalNoise' 
                    baseFrequency='0.33' 
                    numOctaves='1' 
                    stitchTiles='stitch'/>
                </filter>
                <rect width='100%' height='100%' filter='url(#noiseFilter)'/>
            </svg>
        </div>
        <div class="card-back gc gz" data-style="{transform: 'rotateY(' + $r + 'deg)', opacity: $r > 90 && $r < 270 ? 1 : 0}">
            <img src="/static/img/rocket.png">
            <svg xmlns='http://www.w3.org/2000/svg'>
                <filter id='noiseFilter'>
                    <feTurbulence 
                    type='fractalNoise' 
                    baseFrequency='0.33' 
                    numOctaves='1' 
                    stitchTiles='stitch'/>
                </filter>
                <rect width='100%' height='100%' filter='url(#noiseFilter)'/>
            </svg>
        </div>
    </div>
</div>
'''
        case _:
            html = '''
<div id="card" class="card">
<img src="/static/img/psycho.gif">
</div>
'''
    return SSE.patch_elements(html)


if __name__ == "__main__":
    app.run(debug=True, auto_reload=True)