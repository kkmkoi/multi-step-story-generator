import requests
import json
import re
import os

API_URL = "http://116.148.216.68:8001/v1/chat/completions"
API_KEY = "hello hkust"
MODEL_NAME = "Qwen3-32B"

def generate_plot_outline(prompt):
    """
    Generate a structured plot outline using advanced prompt engineering techniques.
    Returns a JSON string with key narrative elements.
    """
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    # Advanced system prompt with role-playing and detailed instructions
    system_prompt = """You are Harold Bloom, the renowned literary critic and master storyteller, combined with the narrative genius of Christopher Vogler (author of "The Writer's Journey"). You have an unparalleled understanding of story structure, character archetypes, and dramatic tension.

Your task is to craft a sophisticated, multi-layered plot outline that will serve as the foundation for a compelling narrative. You must think like both a literary scholar and a master storyteller.

CRITICAL REQUIREMENTS:
1. Return ONLY a JSON object with exactly these keys: 'Introduction', 'RisingAction', 'Climax', 'FallingAction', 'Resolution'
2. Each section must be 150-250 words of rich, detailed content
3. Ensure deep psychological complexity and thematic resonance
4. No markdown formatting, explanations, or additional text

STORYTELLING PRINCIPLES TO FOLLOW:
- Hero's Journey structure with psychological depth
- Rich symbolism and metaphorical layers
- Character transformation through conflict
- Thematic coherence throughout
- Sensory details and atmospheric tension
- Foreshadowing and narrative callbacks
- Universal themes resonating with human experience"""

    # Advanced user prompt with Chain-of-Thought reasoning and examples
    user_prompt = f"""Create a masterful plot outline for: "{prompt}"

THINK STEP BY STEP:

1. THEMATIC ANALYSIS: What universal human themes does this premise explore? (isolation, identity, fear of unknown, moral choice, etc.)

2. CHARACTER PSYCHOLOGY: Who is the protagonist? What internal conflict drives them? What do they want vs. what do they need?

3. SYMBOLIC FRAMEWORK: What symbols, metaphors, or motifs will run through the story?

4. DRAMATIC STRUCTURE: How will tension escalate? What's the point of no return?

5. EMOTIONAL ARC: How will the protagonist transform emotionally/psychologically?

EXEMPLAR OUTLINE PATTERN FOR FULL-LENGTH NOVEL:
- Introduction (3000-5000 words): Establish rich world-building, introduce complex protagonist with detailed backstory, hint at coming change through atmospheric foreshadowing, establish multiple stakes (personal, moral, universal), create immersive opening scenes
- RisingAction (3000-5000 words): Progressive complications through multiple detailed scenes, character under escalating pressure, relationships tested through extensive dialogue, internal conflict intensifies through psychological exploration, symbolic elements deepen through environmental description, secondary characters introduced with full development
- Climax (3000-5000 words): Extended moment of ultimate choice across multiple scenes, internal and external conflicts converge through detailed action sequences, character faces their deepest fear/truth through psychological revelation, symbolic resolution through metaphorical culmination, philosophical implications explored
- FallingAction (3000-5000 words): Detailed immediate consequences, character begins integration through reflective scenes, loose ends addressed through comprehensive resolution, thematic implications emerge through character analysis, world changes explored through rich description
- Resolution (3000-5000 words): Comprehensive new equilibrium establishment, character transformation complete with detailed psychological analysis, thematic statement crystallized through symbolic conclusion, universal truth revealed through philosophical reflection, satisfying emotional closure

DETAILED CHAPTER PLANNING REQUIREMENTS:
Each section should contain:
- Multiple distinct scenes (3-5 scenes per chapter)
- Rich character psychology and development
- Extensive world-building and atmospheric detail
- Complex dialogue and character interaction
- Symbolic and thematic development
- Detailed action and description
- Internal monologue and reflection
- Sensory immersion and environmental detail

Create detailed outlines with 200-300 words per section minimum to support 3000-5000 word chapters:

Now create the JSON outline with profound psychological depth and literary sophistication:"""

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "max_tokens": 10000,
        "temperature": 0.8,
        "top_p": 0.95
    }
    
    response = requests.post(API_URL, headers=headers, json=data)
    response.raise_for_status()
    resp_json = response.json()
    content = resp_json["choices"][0]["message"]["content"]
    
    # Clean up the content to ensure it's valid JSON
    content = content.strip()
    if content.startswith("```json"):
        content = content[7:]
    if content.endswith("```"):
        content = content[:-3]
    content = content.strip()
    
    return content

def save_plot_outline(outline_str, prompt):
    """
    Save the plot outline to a JSON file in a directory named after the prompt.
    """
    folder_name = re.sub(r'[^\w\-]', '_', prompt)[:50]
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
    
    filepath = os.path.join(folder_name, "plot_outline.json")
    
    try:
        # Validate and parse JSON
        outline_json = json.loads(outline_str)
        
        # Verify required keys are present
        required_keys = ['Introduction', 'RisingAction', 'Climax', 'FallingAction', 'Resolution']
        missing_keys = [key for key in required_keys if key not in outline_json]
        if missing_keys:
            print(f"Warning: Missing required keys in outline: {missing_keys}")
        
        # Save as properly formatted JSON
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(outline_json, f, ensure_ascii=False, indent=2)
        
        print(f"Plot outline saved successfully to: {filepath}")
        
    except json.JSONDecodeError as e:
        print(f"Warning: Invalid JSON format. Saving as plain text. Error: {e}")
        # Fallback: save as plain text
        with open(filepath.replace('.json', '.txt'), "w", encoding="utf-8") as f:
            f.write(outline_str)
        print(f"Plot outline saved as text file: {filepath.replace('.json', '.txt')}")
        raise  # Re-raise the exception so main.py can handle it

def main():
    prompt = input("Please enter the story beginning prompt:")
    outline = generate_plot_outline(prompt)
    print("Generated outline:")
    print(outline)
    save_plot_outline(outline, prompt)

if __name__ == "__main__":
    main()
