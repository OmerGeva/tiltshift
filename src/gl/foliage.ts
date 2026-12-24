// Five original single-channel brushes. The top row holds hanging leaves
// and rounded clusters. The bottom row contains the evergreen spray, a
// 16 x 32 distant pine at (64,80) and the right-facing palm frond.
// Spaces leave a gap. The other marks go from occluded to sunlit.
export const side=128,levels=5;
const ramp=' .:-~=+ox*O%#@';
const art=
  '                                                                                                                                '+
  '                                                                                                                                '+
  '                                                                                                                                '+
  '                                                                                                 ==~                            '+
  '                             xxxxx                                                              +oo+=                           '+
  '                          ox******xx                                                           oxxxo+~                          '+
  '                         ox*********x                                                          xxxxxo=                          '+
  '                        ox*****O*****x                                                        o****xo+                          '+
  '                       oxx****OOO****xo                                                      ~o****xx+                          '+
  '                     +ooxx****OOO****xooo                                                   =+++==xxxo+~                        '+
  '                    +oxoxx**********+oxxxx                                          =++=   +oxxooo+=xxo+                        '+
  '                   +oxxoxx*********+oxxxxxx                                        =oooo+=+ox*oxxxxo+xo+=~                      '+
  '                  =oxx=oxxx*******+ooxxx**xx                                       oxxxxo+~x**ox***xo=++++~                     '+
  '                  +oxx*ooxxx******+oxxx****xo                                      ox***x~==~Ox*****+oooo+=-                    '+
  '                 =ooxx*+ooxxx****=+oxx*****xx                                      x****++++=~:*OOO*xxxxxo+~                    '+
  '                 +oxx**+oooxxxxxx+ooxx******xooooo                                 x***+oooo+=:*O=+ox*xxxo+==                   '+
  '                 +oxx**=+ooooxxxx+ooxx******xxxxxxxo                              ~~**~=====+=~====x***xxo+==~    +==           '+
  '                ++oxx***=+++oooo~+ooxx******xoxxxxxxo                            -~=:~=+++++==+oooo++=*xxo+=o+=+oooo+=~         '+
  '               +o+oxx***O~==++++~+ooxxx****xxox****xxo                          -~~-==+ooooo=ooxxxoooo+O**o~xoo=xxxoo+=         '+
  '              +ox=ooxx***OOOO~==~++oxxxx***xxox*****xx                         --~~=+=+oxxxx+oxxxoxxxxo+O**o*+++xxxxo+=:        '+
  '             +oxx=+oxx****OOOOO**=+ooxxxxxxxox******xxo                        -~~~=+oooxxxx+ox**x****xo+O*x+xoo=xxoo+=         '+
  '            =+oxx*+oxx**********x~++ooxxxxxooxx*****xxo                       :::..::.+===~:.ox*o**OO**xoO*x+xxo+~ooo+~         '+
  '           ~+oxx**+ooxx********xxx=+ooxxxxooxxx*****xxo                    -~~~.:-----=+o++=-:x*x*OOOO*xo**o=*xxo=xo+=          '+
  '          ==+oxx**=+oxx******xxoxx~=+oooooo=xxxx***xxxox+                 -====.--~~~~ooooo+=++=~OOO~-**o*xo-**xo=xo=--         '+
  '         =+=+oxx***+ooxxxxxxxo+ooxx=++ooo++ooxxxxxxxxxoxx+            ~====++++:-~===+ox:---+oo++=~++=~*oxo=***xo=xo++=~        '+
  '        ~=+=+oxx***=+oxxxxxoo*=+oxxx=++++++oooxxxxxxoo*xxo          -==+++=+o-~.-~===o:-~====~oo+=+oo++~=o+=**xx+xxo+o+=        '+
  '       -=++=ooxx****+ooooo+xxxx+ooxx~=++=~=+oooxxxooo***xx+         =++ooo+o-~==-~==+:~==++++=oo+=oooo+=-+o+=*xo+oo+=xo+~       '+
  '       ~=+o=ooxx****=++++ooxxxxo+ooxx~==xx=++oooooo+****xxo        ~=+ooxx+:~=++:~==+-~=+++o++=oo+x-ooo+~xxoo+~::+=~*xoo=~      '+
  '       =++o=ooxx*****+=~++ooooo+x++oox~xxoo==+ooo++****xxxo         +ooxxx+-==+oo-~=:~=++oooo+++o-=***xx+xxxo+=~-:~+++=~=oo+=   '+
  '       =++o=ooxxxx**xxxoo=+ooo+=xx=+ooxxoo=x==+++=xxx*xxxoo         =+oxxx:~=++ooo-~-~=++ooooo=o-=*OO**xoxxxo+=-~-.ooo+=~ooo++~ '+
  '      :=++o=+oxxxxxxxoooo+=+++=xxx~=+oooo+xxx~==~xxxxxxxxoo          +oxxx:~=++o-~-:~-=++oooo++o=+OOOO*xoxxoo+==~-:xoo+=~xooo+= '+
  '      -=++o=+oooooooooooo=+o==xxxx~==++o+=xxx~~oooxxxxxxxo+=          +oxx:~=++==++:~=~=++oo+o+o=*OOOO*xoxoo+=-==~:xoo+=~xooo+= '+
  '     :~~++o=+oooo++++oooo=+oooxxxx-==+=+=ooooo=++ooooxxxoo+=            +o~-~==+ooo:~==+~==++==o=xOOO**x+xo+=~===~--oo+=~+oo++= '+
  '     -~~++o=+++===++++ooo~=+oooxxx-~=++oooooooo=++oooooooo+=             ~~+o~+oxx=:-~=+++~~~+=~++****xoxxo~oo++~~-~oo+=-+o++=~ '+
  '    :-~~=+o~~x:~~==++++++-=++oooooo~==++ooooooo+==++++++o++=              ~=+ooxx~+.-~====~++=~=+oxxxxoooo+xxoo+=~:-:+=~++++==- '+
  '    .-~~=+ooooo-~===++++++~=++ooooo~~==+++oooo++=o~===++++=~              -=:-ox*=+o:-~~~====++=+oxxx=++++=xxoo++~==~~~++===~-  '+
  '    .-~~=+++ooo+-~===+++==-~=++++oo+-~==+++++++=~++++~~~===~               :~=ox*=ooxx***x=++oo~+oxxxx=~-xxxxoo+=~===~-+==--    '+
  '     -~-=+++++=x:-~======~++~==+++++=-~===++++==+++++++++==~-              ~==+x*=ooxx**xo=+oox-++ooo+-++=-xooo+=~===~~-=~      '+
  '     -~~====~+oxx-~~===~~+++o-~===+===-~~===+==~=++++++====~-             -~=++o*=+oxxxxxo+ooxx+~=++o+=++=~-oo+=~+===~~-.       '+
  '     :~~=====+ooxx-~~~~~=+++-==-~~==~~=+-~~===~===========~~-             ~=++ooo=+ooxxxo++oxx~+ooooo+=o+=~-++=~-+===~~-:       '+
  '     :-~=====+ooxxx-~~-==+++~==++o-~x-==++-~~~~~~=====~~~~~~-            .~=++ooo~++ooo+=o+oxx~++oooo+=++=~:==~:++~~~~--.       '+
  '     :-~===~~++ooxxx--~==+++~=+++oooxx~==+++----~~~~~~~----::             ~=++oooo~===oooo+=ox-=++++++=-==---++++=~~---:.       '+
  '     .-~~~~-~=+oooxxx-~===++~==++oooxxx~==+++oo:------:::                 -~=+++o+-=+++o++==-:~~=++++==-=~:===++=~--::..        '+
  '      :----~~==+oooxo-~~==++-~=++ooooxxx~~==++++++====~-                  =+~==+===~==+++=ox-:~:~=====~:-:--~===~.....          '+
  '      :-::-~~~==+ooooo-~~==++~=++oooooxxx-~===+++=~==~~                   =ooxox*OO=-~===~xx::~=:-~~~--o~-:::-~-=~-.            '+
  '      .  :--~~~==++ooo:-~~==+~==++ooooooooo-~=======~~-                   =oxxox*OOOO--~~oxx*:~==++..xxo+xxxxoo+=~:             '+
  '         .:--~~~~=+++++:-~~==-~=++oooooooo++~~~==~=~~~-                   -+xxox**OOO*.~=+oxxx-~====oxxooxxxxoo+--.             '+
  '          .:--~~~~=+++=+:-~~==~==+++ooo+++=--~~-~~~~~-.                  -==ox+xx****x-=++oxxx:--~-ooooo+ooooo+=~:~             '+
  '           .:--~--~===~++:-~~~-~=+++++++=.::---~~~~~--                   ~=+oo=oxx**xo-=+=+oooo+x~++oooo+ooo++==+=~             '+
  '            .:----:-~~+++o:-~~:~==++++==+++.::---~~--:                   ~=+ooo+ooxo++-=++=++++oo-==++++=+++==~-++=             '+
  '             .:-:: ~~-=+++o:----~=====~+++++..::----:                   :~=+oooo=+==+++~=++~==~++=-~====+~~~~-++++=~            '+
  '              .::  -~==++++o::-~~=~~~+++++++==..::-:.                   :~=+ooooo-~~===-=+oooo~~~--:~~~-+oooo+++++=~            '+
  '               .   -~===++++++:--~-===+++===~   ..::                     ~=++ooo+==--~--=+oooo=~:::::::~=++++======~            '+
  '                   -~~==+++++++:-~~========~-      .                     -~==++=       -=++oo+..::::.. -~===~~====~-            '+
  '                   :-~~===+++++.--~~======~-                                            ~=+++=          -~-.-~~~~~~-            '+
  '                    :-~~===+++==:--~~==~~~-                                             -~==~               .:-----:            '+
  '                     :-~~=======~:--~~~~~-                                               :-                   .:::.             '+
  '                      :--~~====~~ :--~--:                                                                                       '+
  '                        --~~~=~~-  :---:                                                                                        '+
  '                         :--~~~-    .:                                                                                          '+
  '                           :---:                                                                                                '+
  '                            .:-                                                                                                 '+
  '                                                                                                                                '+
  '                                                                                                                                '+
  '                                                                                                                                '+
  '                            ::-=+~-:                                                            %%%                             '+
  '                        ++==:-~+o=~-                                                             %%%                            '+
  '                        xooo.==+o=+~=+ooooo                                                      =%%%                           '+
  '                        :~-:~+~--~x+=+++=                                                         %%%=                          '+
  '                   ===~~~~~~o::---~*~~~                                                          xx%%% xx                       '+
  '                   o+++=~-~+=:~~=~~+o~~++                                                        oox%%%xx                       '+
  '                     +~:::=o--~++===o=~+ooxx                                                      +oo%%%oo                      '+
  '                   o*o==~=++-~=+o+=~+o=~=++                                                        ++%%%+++                     '+
  '                 ooo+o*xo++==+o+o++==+o+==++                                                    *   ==%%%==   *                 '+
  '                  ~~--=xxxoo++-:-~+x+++oooooooox                                                 xx* ~=%%%~ ***                 '+
  '               ~~~~~~~+ooxxoo::-~-~ox+++++==+ooxxx                                                oxxxx%%%*xxxxx                '+
  '            oo+++=~~=+o=-+oo=:~=+=~~+o~=+x=~~==                                                    oooox%%%xxooo                '+
  '             xoo=---++=~--~+--=+o++~~~~==+o+==ooo                                                  ++++o%%%ooo++                '+
  '              xoxxoo+++===~+~=++oo+o+===++++oooooxxxx                                           *   ===++%%%++++   O*           '+
  '             ++~=+xooooo++oo+ox=+ooxx+==+++++=~=+++oxx                                           xx*  ===%%%==== ****           '+
  '             +-:-o=~==+o+oxo+o----+x*xo++oxx+x+==+                                               ooxxxx  ~%%%~ ***xxx           '+
  '            Oxooo++++==oxx+=o:~~==~+o*x***o==+o+=+oox                  @                          +oooxxxx%%%*xxxxxoo           '+
  '            +o****xxxooxoooo=-~=+=~=xxxxxo+=++ooooo+o                  %%                          +++oooox%%%xooooo+           '+
  '            o++=+ooxoxxo++++-~=+o+++xxo+=+o+=====o++=                 O#O                      x*   ==+++oo%%%ooo++++   OO      '+
  '            =======o*xooooo+~+++oo+oo++~~++o+~~==oo++                 **x*                      xxx*  ===++%%%++++== O****      '+
  '       **xxxoooo++x*oooo+ooo+oo=++oxo=++=+o+xo++o+++oo               xxoxxx                      oxxxx* ~===%%%=== ****xxx      '+
  '         ***xxxoxxoo+++===~~o+:---+xx++oxxx****x++++ooooo              +o                         ooooxxx* ~%%%  ***xxxxo       '+
  '           o==+x*xoxxoo++==+x:~===~o*x++xxxo+++xo~~~=                 xoOx                  **     ++ooooxxx%%%*xxxxxoooo     O '+
  '          ===+x*oo++oooo+++o~~=+o+==+xx+~~= -=++oo=~=+o              O%x*ox                  x***   =+++oooo%%%xxooooo++   OOO  '+
  '       o+oooo*xxoo++++=++ooo~=+ooo++++oxo+==o+oo:+x+=oooox          O**ox*oO                  xxx**  ===+++oo%%%oo+++++= OO***  '+
  '     *xx+oxx*o+oxxxoo+=+xo++=oooxooooo=+xx+=xxx**xx*+~~=            xo=++o~                    ooxxx** ~===++%%%+++== O*****x   '+
  '       ~==*xo++oooxxooxx+===o*o==+o*xo=~+xxoo+ooo~=++o===             =++o               *      +oooxxx** ~==%%%=== ****xxxxx   '+
  '     +oooo++++=~~--=o***xxxo*=-~~~=**xx+o+o*o==oo+oooxxxxoo         *Oo*xo*               **     +++oooxxx** %%% ***xxxxxooo    '+
  '    xxxxxooooo+++=+xxooxOOOOx-++++~x*O%Oo+o+x*++oooo+=+oo=         O%xxo*oo*x              xx**   =++++oooxxx%%%xxxxxooooo+   O '+
  '     xxo++oxo+=++x*o=ooo o**+==+o++oOO*o=+o==o*o===++:~ooo        *Oxooxoox+o*              xxxx** ===++++ooo%%%xooooo++++  OOO '+
  '     x+xo o+===+*o+o**xxo++=~++oxoo+xoxx=+o+~+o*x+++o  +x           ==+++~o                  ooxxx**  ===+++o%%%oo+++++= OO**** '+
  '      oxoooo++xx+++=+x**xxoooxxoxoxxoox*++xo~+o=o*o+oxxxx            ~o+x=                    +oooxxx** ~===+%%%+++== O*****xxx '+
  '      **xxxox*o++o+ oxo=+oxx*x=~~=***x*OOOOOo=o=~+*xooooxx         +x**xoxo*                    +ooooxxx** ==%%%==  ****xxxxoo  '+
  '        ===xx++=ooooooooo**OO~-==~=O**xoxxxx =oo~=oxx==+          ***xx*oxo**               *    +++ooooxxx* %%% ***xxxxoooo    '+
  '     *xxoxx=ox++x*O*xoxx**x*=~+++o=x***oooxx*xxx ~+o=xo+ox       O**x=+ooxxxoo*              ***  ==+++oooxxx%%%xxxxooooo++   O '+
  '       oxo++xx ox ++==xOxoox~+=ox+++OoxO*ox******Ooo~=xo+ox        +==+o===o                  xx** ===++++ooo%%%ooooo+++++ OOO* '+
  '       oxx xx +oooooo**ooooo=++oxoo+*xx*O*ooooox   oo~+xx            ~+=o+                     xxxx** ===++++%%%o++++== OO****  '+
  '       x*  *****x+oxO*oo* xxxoooxoxooxxxxO*ooxx**   x =ox           oo+xox+x*                   ooxxx** ~===+%%%+=== O****xx    '+
  '       *  x  *xo++xOxo+xO%**xx~-~=*x+xox*+*Oxx**OOOOOO  x         *o*xxoxx+o+*                   ooooxxx*  =%%%== ****xxxxx     '+
  '            xxxxx**+xx ** *Ox~~====*oxOOOxxx%*oxxxx              Oxo*xo+++ooxxo                   ++oooxxxx*%%% **xxxxxoo       '+
  '            Oxx*Oxoo*x **xxx=~=+o++x*ox***xxxO*ox**               o+===~~=+x=                      ++++oooxx%%%xxxooooo+        '+
  '            ++o*xoox*  OOOxx==+oxoo+*xox** ox+*O*OOO%               =  ++  +                   **   ==+++ooo%%%oooo+++   OO     '+
  '          *xx**o** **  O oooo+ooxxo+o*xxx**x*+o*%xx*OO%                ~~                       xx** ===+++%%%+++++== O**       '+
  '            *xxx*  O   *****ooxo*xoxoxOoooo x*+xx**xO                  ~-                        xxxx* ~===%%%==== *****        '+
  '            xO *O  O %%%*xO*ox*o*xoO**oOxxxxx* x*+*O*O%                ~~                         ooxxx* ~=%%%= ***xxx          '+
  '            OO     O  *xxOO***xo*o+x**=oOxx***O*O x*O                  ~=                         +oooxxxx%%%**xxxxoo           '+
  '                  OOOO*xOOx*O*+o*xo *O~oxOoooxx O  *                                               ++oooox%%%xxooooo            '+
  '                     xo*O**O*ooxOxx *O ooxOx**                                                      ++++o%%%ooo+++              '+
  '                    **O%x**%xoxxOx*O   ooo*Ox*OO                                                 *  ===++%%%+++==  O            '+
  '                   %**%**O*%xx*+OoxO%   *+**xo                                                   xx* ~==%%%==== **              '+
  '                   x*O*OOO %*O+=Oxo*%   * *ox**                                                   xxx* ~%%%~ **xx               '+
  '                  %%%*O%O  OOx=+Oxox      *Oo*x                                                   ooxxx%%%xxxxx                 '+
  '                   OO*%%%    OoxOxx*      *% *                                                    +oooo%%%oooo                  '+
  '                    % %       o**x*O                                                               ++o%%%o++                    '+
  '                             o*+xx+*O                                                              =+%%%++=                     '+
  '                             **=xxo                                                                ==%%%=                       '+
  '                             O +x*o                                                              x  %%% **                      '+
  '                               o***                                                              xx%%%xx                        '+
  '                               o*O*                                                              o%%%o                          '+
  '                               ~=                                                                +%%%                           '+
  '                                                                                                 %%%                            '+
  '                                                                                                %%%                             '+
  '                                                                                                                                ';

let atlas:Uint8Array<ArrayBuffer>|undefined;
export function leaves(){
  if(atlas)return atlas;
  const shade=new Uint8Array(128);
  for(let i=1;i<ramp.length;i++)shade[ramp.charCodeAt(i)]=66+12*i;
  const pixels=new Uint8Array(side*side);
  for(let i=0;i<pixels.length;i++)pixels[i]=shade[art.charCodeAt(i)];
  return atlas=pixels;
}

// WebGPU has no generateMipmap. Stop before neighbouring brushes bleed.
export function mipmaps(){
  const result=[leaves()];
  for(let level=1;level<levels;level++){
    const src=result[level-1],w=side>>level,dst=new Uint8Array(w*w);
    for(let y=0;y<w;y++)for(let x=0;x<w;x++){
      const a=y*4*w+x*2,b=a+2*w;
      dst[y*w+x]=(src[a]+src[a+1]+src[b]+src[b+1]+2)>>2;
    }
    result.push(dst);
  }
  return result;
}
