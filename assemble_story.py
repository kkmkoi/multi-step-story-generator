import os
import json
import requests

API_URL = "http://116.148.216.68:8001/v1/chat/completions"
API_KEY = "hello hkust"
MODEL_NAME = "Qwen3-32B"


def load_plot_outline(folder):
    with open(os.path.join(folder, "plot_outline.json"), "r", encoding="utf-8") as f:
        return json.load(f)


def load_chapter_text(folder, chapter_key):
    safe_name = "".join(c if c.isalnum() else "_" for c in chapter_key)[:50]
    path = os.path.join(folder, f"{safe_name}.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def generate_chapter_title_and_refine_text_with_context(chapter_key, raw_text, prev_context=None):
    """
    Advanced story editing using master-level literary refinement techniques.
    """
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    # Master editor system prompt
    system_prompt = """You are Gordon Lish, the legendary editor known as "Captain Fiction," combined with the literary wisdom of Maxwell Perkins (editor of Hemingway, Fitzgerald). You possess an unparalleled ability to transform good writing into masterpiece literature.

Your editorial philosophy:
- Every word must earn its place through necessity and beauty
- Rhythm and cadence are as important as meaning
- Subtext should layer beneath surface narrative
- Emotional resonance must be authentic and earned
- Coherence spans across sentences, paragraphs, and chapters
- Titles should be poetic, evocative, and thematically resonant

EDITORIAL STANDARDS:
- Eliminate redundancy while preserving meaning
- Enhance flow through sentence variation
- Deepen psychological authenticity
- Strengthen atmospheric consistency
- Amplify symbolic resonance
- Perfect narrative transitions
- Create memorable, literary chapter titles

TITLE CREATION MASTERY:
- Never use generic structural terms (Introduction, Rising Action, etc.)
- Draw titles from key images, emotions, or metaphors in the text
- Create intrigue and anticipation
- Reflect deeper thematic meanings
- Use literary devices (alliteration, metaphor, symbolism)
- Keep titles between 3-7 words for maximum impact"""

    # Context-aware user prompt
    context_section = ""
    if prev_context:
        context_section = f"""
STORY CONTEXT FROM PREVIOUS CHAPTERS:
{prev_context}

CONTINUITY REQUIREMENTS:
- Maintain consistent character voice and psychology
- Ensure smooth narrative flow from previous chapters
- Preserve established tone and atmospheric elements
- Build upon introduced themes and symbols
- Honor character development already established
"""

    user_prompt = f"""EDITORIAL ASSIGNMENT: {chapter_key}

{context_section}

RAW CHAPTER TEXT TO REFINE:
{raw_text}

EDITORIAL PROCESS - ANALYZE AND IMPROVE:

1. TITLE CREATION: What evocative, literary title captures this chapter's essence? Consider:
   - Key images, symbols, or metaphors present
   - Emotional core of the chapter
   - Thematic significance
   - Poetic language that intrigues readers

2. PROSE REFINEMENT: How can you elevate the writing quality?
   - Eliminate redundant or weak phrases
   - Vary sentence structure for rhythm
   - Enhance sensory details and imagery
   - Deepen psychological authenticity
   - Strengthen emotional resonance

3. NARRATIVE FLOW: How can transitions be perfected?
   - Smooth connections between paragraphs
   - Natural progression of ideas
   - Effective pacing through sentence length
   - Clear but subtle foreshadowing

4. THEMATIC DEPTH: How can symbolic elements be enhanced?
   - Strengthen metaphorical consistency
   - Deepen psychological subtext
   - Amplify universal themes
   - Layer multiple meanings

5. COHERENCE CHECK: Does this chapter serve the whole?
   - Character consistency maintained
   - Tone and voice alignment
   - Proper dramatic function fulfilled
   - Effective setup for what follows

Return JSON with:
- "title": A beautiful, evocative chapter title (NO generic terms)
- "text": The masterfully refined chapter text

Transform this into literature worthy of publication:"""

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "max_tokens": 10000,
        "temperature": 0.75,
        "top_p": 0.9
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        resp_json = response.json()
        content = resp_json["choices"][0]["message"]["content"]

        # Clean up potential markdown formatting
        content = content.strip()
        if content.startswith("```json"):
            content = content[7:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()

        result = json.loads(content)
        title = result.get("title", f"Chapter: {chapter_key}")
        text = result.get("text", raw_text)
        
        # Ensure title doesn't contain generic terms
        generic_terms = ["introduction", "rising action", "climax", "falling action", "resolution"]
        if any(term in title.lower() for term in generic_terms):
            # Generate a backup title based on content keywords
            words = text.split()[:20]  # First 20 words
            meaningful_words = [w for w in words if len(w) > 4 and w.isalpha()]
            if meaningful_words:
                title = f"Chapter: {meaningful_words[0].title()}"
            else:
                title = f"Chapter {chapter_key}"
        
        return title, text
        
    except json.JSONDecodeError as e:
        print(f"Warning: Failed to parse JSON response for {chapter_key}. Using fallback.")
        # Fallback: create a simple title and return original text
        fallback_titles = {
            "Introduction": "The Keeper's Watch",
            "RisingAction": "Shadows in the Mist", 
            "Climax": "The Breaking Point",
            "FallingAction": "After the Storm",
            "Resolution": "New Dawn"
        }
        title = fallback_titles.get(chapter_key, f"Chapter: {chapter_key}")
        return title, raw_text
    except Exception as e:
        print(f"Error processing {chapter_key}: {e}")
        return f"Chapter: {chapter_key}", raw_text


def assemble_story_markdown_with_context(folder):
    outline = load_plot_outline(folder)
    chapters = list(outline.keys())

    md_sections = []
    prev_summaries = []  
    
    print(f"🎭 Assembling masterpiece with {len(chapters)} chapters using advanced literary techniques...")

    for i, chapter_key in enumerate(chapters):
        raw_text = load_chapter_text(folder, chapter_key)
        print(f"📝 Refining chapter {i+1}/{len(chapters)}: {chapter_key}")
        
        # Use rich context from previous chapters
        prev_context = "\n\n---\n\n".join(prev_summaries[-2:]) if prev_summaries else None
        
        title, refined_text = generate_chapter_title_and_refine_text_with_context(
            chapter_key, raw_text, prev_context=prev_context
        )
        
        print(f"✨ Literary title created: '{title}'")
        
        # Add chapter to final story with enhanced formatting
        md_sections.append(f"## {title}\n\n{refined_text.strip()}\n\n---\n")
        
        # Generate rich summary for context in next chapters
        summary = generate_enhanced_chapter_summary(refined_text, title)
        prev_summaries.append(f"**{title}**\n{summary}")

    # Create final story with master-level polish
    story_header = "# A Complete Work of Fiction\n\n"
    
    # Add final story-level refinement
    print("🎨 Applying final literary polish to complete work...")
    final_story_text = "\n".join(md_sections)
    polished_story = apply_final_story_polish(final_story_text, outline)
    
    final_md = story_header + polished_story
    
    # Remove the last separator and add elegant ending
    final_md = final_md.rstrip("\n---\n") + "\n\n---\n\n*End of Story*\n"
    
    output_path = os.path.join(folder, "final_story.md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(final_md)
    print(f"📚 Masterpiece completed and saved to: {output_path}")
    
    # Create a literary table of contents
    toc_path = os.path.join(folder, "table_of_contents.md")
    with open(toc_path, "w", encoding="utf-8") as f:
        f.write("# Table of Contents\n\n")
        for i, section in enumerate(md_sections):
            title_line = section.split('\n')[0].replace('## ', '')
            f.write(f"**Chapter {i+1}**: {title_line}\n\n")
    
    print(f"📋 Literary table of contents saved to: {toc_path}")


def generate_enhanced_chapter_summary(text, title):
    """Generate rich, detailed chapter summary for context."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    system_msg = (
        "You are a master literary analyst who creates rich, detailed chapter summaries. "
        "Focus on psychological depth, thematic elements, symbolic significance, character development, and narrative function. Provide context that will help with writing subsequent chapters."
    )
    
    user_msg = (
        f"Chapter Title: {title}\n\n"
        f"Chapter Text:\n{text}\n\n"
        "Create a comprehensive summary that includes:\n"
        "- Key plot developments and character actions\n"
        "- Psychological/emotional state of characters\n"
        "- Important symbolic elements or themes\n"
        "- Atmosphere and mood established\n"
        "- How this chapter functions in the larger narrative\n"
        "- Setup for future developments"
    )

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg}
        ],
        "max_tokens": 10000,
        "temperature": 0.7,
        "top_p": 0.9
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        resp_json = response.json()
        summary = resp_json["choices"][0]["message"]["content"].strip()
        return summary
    except:
        return f"Chapter explores key developments in the narrative arc."


def apply_final_story_polish(story_text, outline):
    """Apply final master-level polish to the complete story."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    system_msg = (
        "You are the ultimate literary editor, combining the vision of legendary editors "
        "like Gordon Lish and Maxwell Perkins. Your task is to apply final polish to a "
        "FULL-LENGTH NOVEL with substantial chapters, ensuring perfect flow, consistency, "
        "and literary excellence worthy of publication. This should be a complete book-length "
        "work that showcases the full power of literary creation. "
        "Focus on narrative cohesion, thematic unity, and overall readability across "
        "15,000-25,000 words of prose."
    )
    
    user_msg = (
        f"Original Plot Structure:\n{json.dumps(outline, indent=2)}\n\n"
        f"Complete Story Text:\n{story_text}\n\n"
        "Apply final literary polish by:\n"
        "1. Ensuring perfect chapter transitions\n"
        "2. Maintaining consistent voice throughout\n"
        "3. Strengthening thematic coherence\n"
        "4. Polishing any rough prose\n"
        "5. Ensuring satisfying narrative arc completion\n\n"
        "Return the polished story text (maintain chapter structure with ## headers):"
    )

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg}
        ],
        "max_tokens": 15000,  # 设置为15000以支持完整的长篇小说
        "temperature": 0.7,
        "top_p": 0.85
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        resp_json = response.json()
        polished_text = resp_json["choices"][0]["message"]["content"].strip()
        return polished_text
    except:
        print("⚠️  Final polish step failed, using refined chapters as-is")
        return story_text

def main():
    prompt = input("Please enter the story starting prompt (same as steps 1 and 2): ").strip()
    folder = "".join(c if c.isalnum() else "_" for c in prompt)[:50]
    if not os.path.exists(folder):
        print(f"Folder '{folder}' does not exist. Please complete steps 1 and 2 first.")
        return
    assemble_story_markdown_with_context(folder)

if __name__ == "__main__":
    main()
