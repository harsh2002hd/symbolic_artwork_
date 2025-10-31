import random
from datetime import datetime
from typing import Dict, List, Any

# Frequency options in seconds
FREQUENCY_OPTIONS = {
    '30s': 30,
    '60s': 60,
    '2m': 120,
    '5m': 300,
    '10m': 600,
    '30m': 1800,
    '1h': 3600,
    '2h': 7200,
    '3h': 10800
}

# Store current settings
current_settings = {
    'frequency': '5m',
    'consistency': 50,
    'serendipity': 0
}

async def generate_artwork(user_persona: Dict[str, Any], frequency: str, consistency: int, serendipity: int) -> Dict[str, Any]:
    """
    Generates a symbolic artwork using Pollination AI based on user persona
    
    Args:
        user_persona: User's deep persona model
        frequency: How often artwork changes
        consistency: How similar new artwork is to previous (0-100)
        serendipity: Randomness factor (0-100)
        
    Returns:
        Generated artwork data
    """
    try:
        # Update current settings
        if frequency:
            current_settings['frequency'] = frequency
        if consistency is not None:
            current_settings['consistency'] = consistency
        if serendipity is not None:
            current_settings['serendipity'] = serendipity

        # Create the meta prompt based on user persona and settings
        prompt = _create_meta_prompt(user_persona, consistency, serendipity)
        
        # Return the prompt so the frontend can use it with our proxy
        return {
            'prompt': prompt,
            'timestamp': datetime.now().isoformat(),
            'settings': current_settings.copy()
        }
    except Exception as e:
        print(f'Error in generate_artwork: {e}')
        raise e

def _create_meta_prompt(user_persona: Dict[str, Any], consistency: int, serendipity: int) -> str:
    """
    Creates a detailed meta prompt for generative symbolic art
    
    Args:
        user_persona: User's deep persona model
        consistency: Consistency level (0-100)
        serendipity: Serendipity level (0-100)
        
    Returns:
        Formatted prompt for Pollination AI
    """
    # Base prompt structure for symbolic art
    prompt = "Generative symbolic evolving art, "
    
    # If serendipity mode is enabled, reduce reliance on user persona
    if serendipity > 70:
        prompt += "abstract symbolic composition, "
    elif user_persona and len(user_persona) > 0:
        # Incorporate user persona elements
        prompt += _build_persona_based_prompt(user_persona) + ", "
    else:
        # Default symbolic elements
        prompt += "meaningful abstract symbols, personal archetypes, "
    
    # Add artistic style elements
    prompt += "high quality, intricate details, vibrant colors, "
    prompt += "digital art, generative art style, "
    
    # Adjust based on consistency setting
    if consistency > 80:
        prompt += "cohesive visual theme, consistent color palette, "
    elif consistency < 20:
        prompt += "diverse visual elements, contrasting styles, "
    
    # Add some randomness for variation
    prompt += _get_random_artistic_elements()
    
    # Ensure we stay within reasonable prompt length
    if len(prompt) > 900:
        prompt = prompt[:900]
    
    return prompt

def _build_persona_based_prompt(user_persona: Dict[str, Any]) -> str:
    """
    Builds a prompt section based on user persona
    
    Args:
        user_persona: User's deep persona model
        
    Returns:
        Persona-based prompt elements
    """
    elements = []
    
    # Extract key persona traits
    if user_persona.get('interests') and len(user_persona['interests']) > 0:
        elements.append(', '.join(user_persona['interests'][:3]))
    
    if user_persona.get('values') and len(user_persona['values']) > 0:
        elements.append("representing values of " + ' and '.join(user_persona['values'][:2]))
    
    if user_persona.get('personality_traits') and len(user_persona['personality_traits']) > 0:
        trait = user_persona['personality_traits'][0]
        elements.append(trait + " aesthetic")
    
    if user_persona.get('favorite_colors') and len(user_persona['favorite_colors']) > 0:
        elements.append("with " + ' and '.join(user_persona['favorite_colors'][:2]) + " color scheme")
    
    # If we have no specific persona data, use general symbolic elements
    if len(elements) == 0:
        return "personal symbolic representation, meaningful abstract forms"
    
    return ', '.join(elements)

def _get_random_artistic_elements() -> str:
    """
    Gets random artistic elements to add variety
    
    Returns:
        Random artistic elements
    """
    styles = [
        "surrealism",
        "expressionism",
        "abstract expressionism",
        "contemporary digital art",
        "generative art",
        "fractal art",
        "geometric abstraction",
        "symbolist art"
    ]
    
    techniques = [
        "layered composition",
        "dynamic brushstrokes",
        "organic shapes",
        "geometric patterns",
        "flowing lines",
        "textural contrasts",
        "depth and perspective",
        "light and shadow play"
    ]
    
    themes = [
        "personal growth",
        "inner journey",
        "self-discovery",
        "transformation",
        "harmony",
        "balance",
        "evolution",
        "metamorphosis"
    ]
    
    random_style = random.choice(styles)
    random_technique = random.choice(techniques)
    random_theme = random.choice(themes)
    
    return f"{random_style}, {random_technique}, theme of {random_theme}"

def get_art_settings() -> Dict[str, Any]:
    """
    Get current art settings
    
    Returns:
        Current settings
    """
    return {**current_settings, 'frequencyOptions': FREQUENCY_OPTIONS}