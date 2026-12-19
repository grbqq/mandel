# mandel

**Mandelbrot kümesini terminalde çiz — ANSI truecolor (yarım blok) veya ASCII.**

Sıfır bağımlılık — sadece Python standart kütüphanesi. Kaçış zamanı matematiği,
24-bit renk paletleri ve yarım blok (`▀`) tekniğiyle terminalin dikey
çözünürlüğünü ikiye katlar.

## Kurulum

```bash
pip install .
# veya kurmadan:
python3 -m mandel --help
```

## Kullanım

```bash
# terminalde renkli çizim (TTY ise ANSI otomatik)
mandel

# ASCII modu (günlük/log/README için)
mandel --mode ascii --width 80 --height 24

# yakınlaştır: merkez ve görünen aralık
mandel --center -0.75,0.1 --span 0.6 --max-iter 200

# farklı palet
mandel --palette fire --width 120 --height 40

# ters parlaklık
mandel --mode ascii --invert
```

### Örnek çıktı (`--mode ascii --width 72 --height 22`)

```
                                          ..:..                         
                                        :#:-@-.-                        
                                        .:@@@@@:.                       
                                 :::..:.@::@@@:::.:.  .:                
                                 .-@@@@@@@@@@@@@@@@%:@%:.               
                               .@.@@@@@@@@@@@@@@@@@@@@#.                
                  ..         ...:@@@@@@@@@@@@@@@@@@@@@@...              
                  ..::..*.+....:@@@@@@@@@@@@@@@@@@@@@@@+-.              
                  ..:@@@@@@@-.:@@@@@@@@@@@@@@@@@@@@@@@@@+.              
               :...-@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=               
       :   ....:=@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=.                
       :   ....:=@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=.                
               :...-@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=               
                  ..:@@@@@@@-.:@@@@@@@@@@@@@@@@@@@@@@@@@+.              
                  ..::..*.+....:@@@@@@@@@@@@@@@@@@@@@@@+-.              
                  ..         ...:@@@@@@@@@@@@@@@@@@@@@@...              
                               .@.@@@@@@@@@@@@@@@@@@@@#.                
                                 .-@@@@@@@@@@@@@@@@%:@%:.               
                                 :::..:.@::@@@:::.:.  .:                
                                        .:@@@@@:.                       
                                        :#:-@-.-                        
                                          ..:..                         
```

## Nasıl çalışır

- Her piksel için `z → z² + c` yinelenir; `|z| > 2` olana kadar geçen adım
  sayısı (**escape time**) rengi belirler. `max_iter`'e ulaşan noktalar
  kümenin içindedir.
- **ANSI modu**: her karakter hücresi 2 dikey piksel taşır — üst piksel ön
  plan (`▀`), alt piksel arka plan rengi. 24-bit renkler (`38;2;r;g;b` /
  `48;2;r;g;b`) HSV'den üretilir.
- **ASCII modu**: yoğunluk rampası ` .:-=+*#%@`; `--invert` ters çevirir.
- Karakterler ~2 kat uzun olduğu için ASCII modunda dikey ölçek 2 ile
  çarpılır; kümeler orantılı görünür.

| Seçenek | Varsayılan | Açıklama |
|---|---|---|
| `--width`, `--height` | 100, 40 | karakter cinsinden boyut |
| `--center X,Y` | -0.5,0 | görüntü merkezi |
| `--span` | 3.0 | görünen x aralığı (küçült = yakınlaş) |
| `--max-iter` | 100 | kaçış için en çok yineleme |
| `--mode` | auto | `ansi` (TTY) / `ascii` |
| `--palette` | ocean | `ocean`, `fire`, `gray` |
| `--invert` | kapalı | ASCII parlaklığını ters çevir |

## Test

```bash
python3 -m unittest discover -s tests -t . -v
```

25 test: kaçış zamanı (iç/dış noktalar, sınırlar), renk dönüşümü (HSV, palet),
ASCII/ANSI çizim boyutları ve çıktı biçimi, CLI seçenekleri ve hata kodları.

## Sınırlar

- Etkileşimli yakınlaştırma yok; her çalıştırma tek kare üretir.
- Görüntü dosyası (PNG/PPM) çıktısı yok; yalnızca terminal.
- Büyük `--max-iter` ve yüksek çözünürlük yavaşlar (saf Python, tek çekirdek).

## Lisans

MIT — [LICENSE](LICENSE)
