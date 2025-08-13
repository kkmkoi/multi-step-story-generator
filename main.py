import requests
import json
import re
import os
import generate_outline
import generate_chapters
import assemble_story

API_URL = "http://116.148.216.68:8001/v1/chat/completions"
API_KEY = "hello hkust"
MODEL_NAME = "Qwen3-32B"

def main():
    """
    Advanced Full-Length Novel Generation Program
    
    Utilizes cutting-edge prompt engineering to maximize LLM creative potential:
    1. Master-level Story Planning & Detailed Plot Architecture
    2. Literary-grade Chapter Generation (3000-5000 words each)
    3. Professional Editorial Assembly & Refinement
    
    Generates complete novella-length works (15,000-25,000 words)
    """
    
    # Enhanced user input with creative guidance
    print("📚 Welcome to the Full-Length Novel Generation System")
    print("This system uses master-level prompt engineering to create publication-quality novels.\n")
    
    print("💡 NOVEL CREATION TIPS:")
    print("- Be specific about setting, character, and central conflict")
    print("- Include emotional or psychological elements for depth")
    print("- Mention themes you want explored (identity, fear, redemption, etc.)")
    print("- Consider adding sensory details or atmosphere")
    print("- Think about complex character relationships")
    print("\nEXAMPLES FOR NOVEL-LENGTH WORKS:")
    print("• 'A lonely lighthouse keeper discovers an ancient creature that challenges his understanding of reality, memory, and the nature of isolation across decades'")
    print("• 'A memory thief in a dystopian city must navigate complex moral choices between erasing traumatic pasts and preserving human identity'")
    print("• 'An elderly botanist finds that her dying garden holds the key to communicating with her deceased daughter, unraveling family secrets spanning generations'\n")
    
    prompt = input("📝 Enter your story prompt: ").strip()
    if not prompt:
        print("❌ Error: Please provide a compelling story prompt.")
        return
    
    # Analyze prompt complexity
    prompt_quality = analyze_prompt_quality(prompt)
    print(f"\n🔍 Prompt Analysis: {prompt_quality}")
    
    print(f"\n📖 === FULL-LENGTH NOVEL GENERATION PROCESS ===")
    print(f"� Novel Concept: {prompt}")
    print(f"🤖 AI Model: {MODEL_NAME}")
    print(f"🧠 Using: Role-playing, Chain-of-Thought, Few-Shot, and Deep Context Techniques")
    print(f"📊 Target Length: 15,000-25,000 words (novella-length)")
    
    # Step 1: Master-level Story Architecture
    print(f"\n🏗️  --- STEP 1: DETAILED NOVEL ARCHITECTURE ---")
    print("🎭 Channeling Harold Bloom & Christopher Vogler for comprehensive plot mastery...")
    
    try:
        outline_str = generate_outline.generate_plot_outline(prompt)
        print("✅ Sophisticated plot architecture completed")
        
        # Validate outline quality
        outline_quality = validate_outline_quality(outline_str)
        print(f"📊 Outline Quality: {outline_quality}")
        
    except Exception as e:
        print(f"❌ Error in plot generation: {e}")
        return
    
    # Save and validate outline
    generate_outline.save_plot_outline(outline_str, prompt)
    folder = "".join(c if c.isalnum() else "_" for c in prompt)[:50]
    print(f"💾 Plot architecture saved to {folder}/plot_outline.json")
    
    # Parse outline for chapter generation
    try:
        outline = json.loads(outline_str)
    except json.JSONDecodeError:
        print("⚠️  JSON parsing failed, loading from saved file...")
        outline = generate_chapters.load_plot_outline(folder)
    
    # Step 2: Literary-grade Chapter Crafting
    print(f"\n✍️  --- STEP 2: FULL-LENGTH CHAPTER CREATION ---")
    chapter_count = len(outline)
    print(f"📚 Crafting {chapter_count} substantial chapters (3000-5000 words each)...")
    print("🎭 Channeling Dostoevsky, Poe, Woolf, Hemingway & Le Guin...")
    
    for i, (chapter_title, chapter_content) in enumerate(outline.items(), 1):
        print(f"  📖 [{i}/{chapter_count}] Creating full chapter: {chapter_title}")
        print(f"  ⏳ Generating 3000-5000 words of literary content...")
        try:
            chapter_text = generate_chapters.generate_chapter_text(chapter_title, chapter_content)
            generate_chapters.save_chapter_text(folder, chapter_title, chapter_text)
            
            # Validate chapter quality
            word_count = len(chapter_text.split())
            print(f"  ✅ Chapter completed ({word_count:,} words)")
            
        except Exception as e:
            print(f"  ❌ Error generating {chapter_title}: {e}")
            return
    
    print(f"📚 All {chapter_count} substantial chapters completed")
    
    # Step 3: Master Editorial Assembly
    print(f"\n🎨 --- STEP 3: NOVEL-LENGTH EDITORIAL ASSEMBLY ---")
    print("✂️  Channeling Gordon Lish & Maxwell Perkins for publication-ready polish...")
    
    try:
        assemble_story.assemble_story_markdown_with_context(folder)
        print("🏆 Full-length novel assembly completed")
        
    except Exception as e:
        print(f"❌ Error in final assembly: {e}")
        return
    
    # Final quality assessment
    final_path = os.path.join(folder, "final_story.md")
    if os.path.exists(final_path):
        with open(final_path, 'r', encoding='utf-8') as f:
            final_text = f.read()
        
        final_stats = calculate_story_statistics(final_text)
        print(f"\n📊 === FULL-LENGTH NOVEL COMPLETED ===")
        print(f"📁 Output Directory: '{folder}/'")
        print(f"📄 Files Created:")
        print(f"   • plot_outline.json (Detailed novel architecture)")
        print(f"   • final_story.md (Complete novel - target 15,000-25,000 words)")
        print(f"   • table_of_contents.md (Chapter overview)")
        print(f"   • Individual chapter files (.txt)")
        print(f"\n📈 Novel Statistics:")
        for key, value in final_stats.items():
            print(f"   • {key}: {value}")
        
        print(f"\n🎉 Your full-length novel is ready for reading!")
    else:
        print("❌ Final story file not found")


def analyze_prompt_quality(prompt):
    """Analyze the quality and potential of the user's prompt."""
    word_count = len(prompt.split())
    has_setting = any(word in prompt.lower() for word in ['island', 'city', 'forest', 'house', 'ship', 'town', 'world'])
    has_character = any(word in prompt.lower() for word in ['keeper', 'woman', 'man', 'child', 'person', 'protagonist'])
    has_conflict = any(word in prompt.lower() for word in ['discovers', 'finds', 'must', 'faces', 'confronts', 'struggles'])
    
    if word_count >= 15 and has_setting and has_character and has_conflict:
        return "Excellent - Rich prompt with clear elements"
    elif word_count >= 10 and (has_setting or has_character) and has_conflict:
        return "Good - Solid foundation for story generation"
    elif word_count >= 5:
        return "Adequate - Basic prompt that will be enhanced during generation"
    else:
        return "Simple - System will add complexity during generation"


def validate_outline_quality(outline_str):
    """Validate the quality of the generated outline."""
    try:
        outline = json.loads(outline_str)
        sections = len(outline)
        total_words = sum(len(content.split()) for content in outline.values())
        avg_words = total_words // sections if sections > 0 else 0
        
        if sections == 5 and total_words >= 500 and avg_words >= 80:
            return "Excellent - Rich, detailed architecture"
        elif sections == 5 and total_words >= 300:
            return "Good - Solid foundation"
        else:
            return "Adequate - Basic structure"
    except:
        return "Warning - May need manual review"


def calculate_story_statistics(story_text):
    """Calculate comprehensive statistics for the final story."""
    lines = story_text.split('\n')
    words = story_text.split()
    chapters = len([line for line in lines if line.startswith('## ')])
    
    # Count sentences (approximate)
    sentences = story_text.count('.') + story_text.count('!') + story_text.count('?')
    
    # Calculate readability
    avg_words_per_sentence = len(words) / sentences if sentences > 0 else 0
    
    return {
        "Total Words": f"{len(words):,}",
        "Total Chapters": chapters,
        "Average Chapter Length": f"{len(words) // chapters if chapters > 0 else 0:,} words",
        "Estimated Reading Time": f"{len(words) // 200} minutes",
        "Sentences": f"{sentences:,}",
        "Avg Words/Sentence": f"{avg_words_per_sentence:.1f}"
    }

if __name__ == "__main__":
    main()


