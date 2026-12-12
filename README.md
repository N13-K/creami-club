# The Creami Club

Streamlit deployment of the 104-recipe CREAMi app, including banana pudding, measured instant pudding mix, blue-accent dark mode, favorites, and combined shopping lists.

## Deploy on Streamlit Community Cloud

Upload these files to a GitHub repository while keeping their paths. In https://share.streamlit.io/ choose Create app, select the repository and branch, and set the entrypoint to `streamlit_app.py`. Use the returned live URL on a phone. The app is not deployed merely by downloading this package.

## Run locally

`python -m pip install -r requirements.txt`

`streamlit run streamlit_app.py`

The HTML interface runs inside Streamlit's supported HTML component. On smaller screens it scrolls within the app frame. Favorites, shopping lists, and theme choices are kept in browser storage when available; they do not synchronize between devices.

Most entries are original flavor variations, not independently kitchen-tested recipes. Base references and adaptation notes are included inside the app. The texture guide is Cold Stone-inspired, not a claim to reproduce its exact formula.
