# 🍺 Drunk-o-meter 🥴

## Background

Mostly for the fun and as this years xmas gift 🎄🎁 to my brother in-law an at the same time try [Streamlit](https://streamlit.io/) out. And thanks to [Stlite](https://github.com/whitphx/stlite) and their site https://edit.share.stlite.net/ made this super easy to share as a QR code to be run within the browser in the phone .. with no need for any installation.

If you like to give see the result you can go [here](https://t.ly/xr9iz).

## Sample video

![drunkometer](https://raw.githubusercontent.com/engdan77/project_images/master/pics/drunkometer.gif)

## Try this out locally

Ensure you have UV installed, then ..

```shell
uvx --with plotly streamlit run https://github.com/engdan77/drunkometer/raw/refs/heads/main/drunkometer.py
```

## Details

To allow modifying the name, gender, weight and etc I also ensured you can pass those as query parameters, if you wish to use this you can modify these to your needs:

```python
NAMN = q.get('NAMN', 'Görans')
VIKT = int(q.get('VIKT', 80))
KON = q.get('KON', 'man')
GRAM_PER_GLAS = q.get('GRAM_PER_GLAS', 12)
DRYCK = q.get('DRYCK', 'ol')
BASE_PIC_SUFFIX = q.get('BASE_PIC_SUFFIX', 'goran')
BASE_PIC_URL = q.get('BASE_PIC_URL', 'https://raw.githubusercontent.com/engdan77/project_images/master/pics/')
PIC_SUFFIX = q.get('PIC_SUFFIX', '.png')
```



