# Symbolic Evolving Art Generator

A generative art system that creates symbolic, evolving artwork personalized to the user's deep persona model. Artworks change at configurable intervals and can be tuned for consistency or serendipity.

## Features

- **Personalized Symbolic Art**: Generates artwork based on user's deep persona model
- **Configurable Frequency**: Change artwork every 30 seconds to 3 hours
- **Consistency Control**: Adjust similarity between consecutive artworks
- **Serendipity Mode**: Create artworks without using persona data for exploration
- **Pollination AI Integration**: Uses Pollination AI for image generation
- **Real-time Display**: Artwork updates live in the browser

## Installation

1. Clone the repository
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the server:
   ```bash
   python main.py
   ```
   or
   ```bash
   npm start
   ```
4. Open your browser to `http://localhost:3000`

## API Endpoints

### Generate Artwork
```
POST /api/generate-art
```
Body:
```json
{
  "userPersona": {
    "interests": ["art", "technology"],
    "values": ["creativity", "innovation"],
    "personality_traits": ["curious", "analytical"],
    "favorite_colors": ["purple", "blue"]
  },
  "frequency": "5m",
  "consistency": 50,
  "serendipity": 0
}
```

Response:
```json
{
  "success": true,
  "artwork": {
    "prompt": "Generated prompt text",
    "timestamp": "2023-07-15T10:30:00.000Z",
    "settings": {
      "frequency": "5m",
      "consistency": 50,
      "serendipity": 0
    }
  }
}
```

### Get Settings
```
GET /api/settings
```

Response:
```json
{
  "success": true,
  "settings": {
    "frequency": "5m",
    "consistency": 50,
    "serendipity": 0,
    "frequencyOptions": {
      "30s": 30,
      "60s": 60,
      "2m": 120,
      "5m": 300,
      "10m": 600,
      "30m": 1800,
      "1h": 3600,
      "2h": 7200,
      "3h": 10800
    }
  }
}
```

### Proxy Image
```
GET /api/proxy-image?prompt={encoded_prompt}
```

## Configuration Options

### Frequency
- `30s`: Every 30 seconds
- `60s`: Every 1 minute
- `2m`: Every 2 minutes
- `5m`: Every 5 minutes
- `10m`: Every 10 minutes
- `30m`: Every 30 minutes
- `1h`: Every 1 hour
- `2h`: Every 2 hours
- `3h`: Every 3 hours

### Consistency (0-100)
- **0**: Radically different artwork each time
- **50**: Balanced mix of familiar and new elements
- **100**: Very similar artwork with consistent themes

### Serendipity (0-100)
- **0**: Fully persona-driven artwork
- **50**: Mix of persona elements and random exploration
- **100**: Completely random artwork without persona influence

## How It Works

1. The system takes a user's deep persona model (interests, values, personality traits, favorite colors)
2. It generates a detailed prompt for Pollination AI based on:
   - Persona elements (when serendipity is low)
   - Consistency settings (affects thematic continuity)
   - Random artistic elements for variety
3. Pollination AI generates the artwork based on the prompt
4. The artwork is displayed in the browser and automatically updates based on frequency settings

## Example Persona Model

```json
{
  "interests": ["art", "technology", "nature", "philosophy"],
  "values": ["creativity", "authenticity", "growth"],
  "personality_traits": ["curious", "reflective", "imaginative"],
  "favorite_colors": ["purple", "teal", "gold"]
}
```

## Technology Stack

- Python with FastAPI
- Pollination AI for image generation
- HTML5/CSS3/JavaScript frontend
- Responsive design for all devices

## License

MIT