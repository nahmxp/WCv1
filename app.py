import streamlit as st
import pandas as pd
from crawler import get_all_links, scrape_page
from ollama_client import get_ollama_models, process_with_llm

st.title("Website Crawler & LLM Dataset Builder")

# Sidebar: Model selection
models = get_ollama_models()
model = st.sidebar.selectbox("Select Ollama Model", models)

# Main inputs
url = st.text_input("Enter starting URL:")
prompt = st.text_area("Enter extraction prompt (comma-separated columns):", "title, description")

if st.button("Start Crawling & Processing"):
    if not url or not prompt:
        st.error("Please provide both URL and prompt.")
    else:
        st.info("Crawling website for links...")
        links = get_all_links(url)
        st.write(f"Found {len(links)} links.")
        progress_bar = st.progress(0, text="Processing links...")
        results = []
        columns = [col.strip() for col in prompt.split(",")]
        table_placeholder = st.empty()
        df = None
        for i, link in enumerate(links):
            page_text = scrape_page(link)
            llm_output = process_with_llm(model, prompt, page_text)
            results.append(llm_output)
            rows = []
            for r in results:
                split_row = [x.strip() for x in r.split(",")]
                if len(split_row) < len(columns):
                    split_row += [""] * (len(columns) - len(split_row))
                elif len(split_row) > len(columns):
                    split_row = split_row[:len(columns)]
                rows.append(split_row)
            df = pd.DataFrame(rows, columns=columns)
            table_placeholder.dataframe(df)
            progress_bar.progress((i + 1) / len(links), text=f"Processing {i+1}/{len(links)} links...")
        if df is not None and not df.empty:
            st.download_button("Download CSV", df.to_csv(index=False), "dataset.csv")
