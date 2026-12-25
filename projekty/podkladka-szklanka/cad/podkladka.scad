// Podkładka pod szklankę: płaski krążek z niską obramówką. Wymiary w mm.
// Druk: spodem na stole, bez podpór. Wysokości są wielokrotnością warstwy 0,2 mm.

srednica_szklanki = 82;    // zmierzona średnica SPODU szklanki
luz      = 0.4;            // luz na stronę (pasowanie luźne: 0,3-0,4)
dno      = 1.0;            // grubość dna (5 pełnych warstw)
wysokosc = 2.4;            // wysokość całkowita razem z obramówką
rant     = 2.0;            // szerokość obramówki
faza     = 0.4;            // fazy: u góry łagodna krawędź, na dole chowa „stopę słonia”

$fn = 360;                 // gładki okrąg

r_wew = srednica_szklanki/2 + luz;
r_zew = r_wew + rant;

assert(rant - 2*faza >= 0.8, "obramówka po fazach za cienka (min. 2 linie druku)");
assert(wysokosc - dno >= 1.0, "obramówka za niska, szklanka będzie z niej zjeżdżać");
assert(dno >= 0.8, "dno za cienkie");

// połówka przekroju obrócona wokół osi
rotate_extrude() polygon([
    [0, 0], [r_zew - faza, 0], [r_zew, faza],
    [r_zew, wysokosc - faza], [r_zew - faza, wysokosc],
    [r_wew + faza, wysokosc], [r_wew, wysokosc - faza],
    [r_wew, dno], [0, dno]]);

echo(str("PODKŁADKA: zewnątrz ", 2*r_zew, ", wewnątrz ", 2*r_wew, ", wysokość ", wysokosc, ", obramówka nad dnem ", wysokosc - dno));
