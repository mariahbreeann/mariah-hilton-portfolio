# Mariah Hilton · Portfolio site (Streamlit)

Three tabs: **Home**, **Portfolio** (Professional and Personal folders) and **Resume**.

## Run it locally
```
pip install -r requirements.txt
streamlit run app.py
```

## Publish
Push this whole folder to a GitHub repo (keep the hidden `.streamlit` folder, since it holds the color theme).
On share.streamlit.io choose **Create app**, pick the repo, and set the main file to `app.py`.

## Editing
- **All text** lives in `content.py`. `app.py` is layout only.
- **Headshot:** save it as `assets/headshot.jpg`. Until then, an "MH" monogram shows.
- **Websites** (`WEBSITES` in `content.py`): each has a `"folder"` (`"professional"` or `"personal"`) and shows at the top of that folder. Screenshots go in `assets/websites/`. The first image is `"screenshot"`, and any extras go in `"screenshots"`.
- **Social content** (`PORTFOLIO_MEDIA`): reels and story series. Images go in `assets/portfolio/professional/` or `/personal/`.
  - `"layout": "row"` shows every image side by side in order.
  - `"layout": "side"` puts the text on the left and the image on the right.
- **Photo cards** (`PORTFOLIO_PROFESSIONAL` / `PORTFOLIO_PERSONAL`): empty for now. Saved drafts are in `PORTFOLIO_PERSONAL_DRAFTS`. Move them up once you have photos.
- **Resume:** `assets/resume/Mariah_Hilton_Resume.pdf` is the download button's file. To update it, replace that PDF and match the text in `content.py` (RESUME_SUMMARY, EXPERIENCE, SKILLS).
- **Colors** (Warm Studio palette): see `.streamlit/config.toml` and the color constants near the top of `app.py`.
