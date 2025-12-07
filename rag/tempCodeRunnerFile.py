

        # Combine all text for chunking
text = ''.join([p['text'] for p in page_texts])

print(f"Total pages: {total_pages}")
print(f"Total text length: {len(text):,} characters")