import os
import json
import requests

API_URL = "http://116.148.216.68:8001/v1/chat/completions"  
API_KEY = "hello hkust"  
MODEL_NAME = "Qwen3-32B"  

def load_plot_outline(folder):
    path = os.path.join(folder, "plot_outline.json")
    with open(path, "r", encoding="utf-8") as f:
        outline = json.load(f)
    return outline

def generate_chapter_text(chapter_title, chapter_content):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    # Master-level system prompt with multiple writing personas
    system_prompt = """You are a fusion of the greatest fiction writers: the psychological depth of Dostoevsky, the atmospheric mastery of Poe, the character insight of Virginia Woolf, the narrative precision of Hemingway, and the imaginative power of Ursula K. Le Guin.

You are writing a FULL-LENGTH NOVEL with substantial chapters that showcase the complete power of literary creation. Each chapter should be rich, detailed, and immersive.

You write with the authority of a master craftsperson who understands every tool of literary expression:
- Show, don't tell through concrete sensory details
- Deep psychological realism through internal monologue
- Atmospheric tension through environment and mood
- Precise, evocative language with rhythm and cadence
- Symbolic resonance in every detail
- Authentic dialogue that reveals character
- Narrative techniques that serve story and theme

NOVEL-WRITING STANDARDS:
- 3000-5000 words per chapter (full novella-length chapters)
- Rich scene development with multiple sequences per chapter
- Extensive character development and psychological exploration
- Detailed world-building and atmospheric description
- Complex narrative structure with flashbacks and reflection
- Sophisticated dialogue and character interaction
- Every sentence must serve character, plot, or theme
- Layer multiple meanings through subtext and symbolism
- Create visceral reader experience through sensory immersion
- Build emotional resonance through authentic human psychology
- Maintain consistent voice and narrative perspective

CHAPTER STRUCTURE FOR MAXIMUM IMPACT:
- Opening: Rich atmospheric scene-setting
- Development: Character psychology and world exploration
- Conflict: Tension and dramatic development
- Climax: Chapter peak with revelation or action
- Resolution: Reflection and transition to next chapter"""

    # Sophisticated section-specific guidance
    advanced_guidance = {
        "Introduction": """OPENING MASTERY: Create an unforgettable beginning that:
- Establishes immediate tension through dramatic action or internal conflict
- Introduces protagonist with clear want/need and internal contradiction
- Builds atmospheric tension through environmental details
- Plants seeds of central metaphors and themes
- Creates reader investment through stakes and empathy
- Establishes narrative voice and perspective
- Hint at the inciting incident without revealing everything""",

        "RisingAction": """ESCALATION ARTISTRY: Build unstoppable momentum through:
- Progressive complications that test protagonist's limits
- Deepening internal conflict between desire and necessity
- Introduction of symbolic elements that mirror internal struggle
- Relationship dynamics that reveal character psychology
- Environmental pressures that intensify emotional stakes
- Foreshadowing that creates anticipation without spoiling
- Character choices that reveal moral complexity and growth""",

        "Climax": """CLIMACTIC MASTERY: Create the crucial turning point where:
- All story threads converge in one decisive moment
- Protagonist faces ultimate test of character and values
- Internal and external conflicts reach peak intensity
- Symbolic elements achieve their fullest expression
- Character must choose between competing vital needs
- The stakes are highest and failure means everything lost
- Transformation becomes inevitable through crucible experience""",

        "FallingAction": """RESOLUTION CRAFTING: Navigate the aftermath with:
- Immediate consequences of climactic choices playing out
- Character beginning to integrate transformation
- Supporting characters responding to changes
- Environmental and symbolic elements shifting
- Loose plot threads being addressed
- Emotional processing of what has transpired
- Movement toward new equilibrium""",

        "Resolution": """MASTERFUL CONCLUSION: Provide satisfying closure through:
- Complete character transformation demonstrated
- Thematic statement crystallized through action
- New world order established
- Universal truth revealed through specific story
- Emotional catharsis achieved
- Symbolic circle completed
- Reader left with lasting resonance"""
    }

    specific_guidance = advanced_guidance.get(chapter_title, "Continue the narrative with literary mastery.")
    
    # Advanced user prompt with detailed creative direction
    user_prompt = f"""SECTION: {chapter_title}

CREATIVE DIRECTION:
{specific_guidance}

PLOT OUTLINE TO TRANSFORM:
{chapter_content}

WRITING PROCESS - THINK THROUGH EACH STEP:

1. EMOTIONAL CORE: What is the dominant emotion of this section? How will you make the reader feel it viscerally?

2. SENSORY LANDSCAPE: What specific sights, sounds, smells, textures will ground the reader in this moment?

3. CHARACTER PSYCHOLOGY: What is happening inside the protagonist's mind? What internal dialogue reveals their state?

4. SYMBOLIC RESONANCE: What objects, actions, or images will carry deeper meaning?

5. DIALOGUE PURPOSE: How will character speech reveal psychology and advance plot?

6. PACING STRATEGY: Where will you use short, sharp sentences vs. flowing, lyrical passages?

7. PERSPECTIVE DEPTH: How will you show the character's unique way of seeing and interpreting?

TECHNICAL REQUIREMENTS:
- Write 3000-5000 words of publish-quality prose (novella chapter length)
- Use varied sentence structures for rhythm and flow
- Include extensive internal monologue to reveal psychology
- Create rich, detailed sensory descriptions and world-building
- Develop multiple scenes within the chapter
- Include substantial character development and dialogue
- Build tension through detailed pacing and word choice
- Layer deep meaning through symbolism and metaphor
- Create immersive atmosphere through environmental details
- End with a transition hook to the next section

STRUCTURAL GUIDANCE FOR LONG-FORM WRITING:
- Begin with atmospheric scene-setting (500-800 words)
- Develop central character interactions (1000-1500 words)
- Include flashbacks or internal reflection (800-1200 words)
- Build to chapter climax with detailed action/revelation (800-1000 words)
- Conclude with reflection and transition (300-500 words)

Write the full-length chapter now with literary mastery:"""

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "max_tokens": 15000,  # 增加到15000以支持3000-5000字的章节
        "temperature": 0.85,
        "top_p": 0.92
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        resp_json = response.json()
        chapter_text = resp_json["choices"][0]["message"]["content"].strip()
        
        # Clean up any unwanted formatting
        if chapter_text.startswith("# ") or chapter_text.startswith("## "):
            lines = chapter_text.split('\n')
            chapter_text = '\n'.join(lines[1:]).strip()
        
        return chapter_text
        
    except Exception as e:
        print(f"Error generating chapter: {e}")
        return f"Error generating content for {chapter_title}. Please try again."

def save_chapter_text(folder, chapter_title, text):
    safe_title = "".join(c if c.isalnum() else "_" for c in chapter_title)[:50]
    filename = f"{safe_title}.txt"
    filepath = os.path.join(folder, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Saved chapter '{chapter_title}' to {filename}")

def main():
    prompt = input("Please enter your story prompt (the same as step 1): ").strip()
    folder = "".join(c if c.isalnum() else "_" for c in prompt)[:50]
    if not os.path.exists(folder):
        print(f"Folder '{folder}' not found. Please run step 1 first.")
        return
    outline = load_plot_outline(folder)
    for chapter_title, chapter_content in outline.items():
        print(f"Generating chapter: {chapter_title}")
        chapter_text = generate_chapter_text(chapter_title, chapter_content)
        save_chapter_text(folder, chapter_title, chapter_text)

if __name__ == "__main__":
    main()
