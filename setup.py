#!/usr/bin/env python3
"""
Setup script for the podcast sentiment analysis project.
"""

import os
import sys
import subprocess

def create_env_file():
    """Create .env file with API key placeholders."""
    env_content = """# Your actual API keys - DO NOT commit this file to version control

# Add other API keys as needed
# SPOTIFY_CLIENT_ID=
# SPOTIFY_CLIENT_SECRET=
"""
    
    env_file = '.env'
    if not os.path.exists(env_file):
        with open(env_file, 'w') as f:
            f.write(env_content)
        print(f"✅ Created {env_file}")
    else:
        print(f"⚠️  {env_file} already exists, skipping creation")

def create_env_example_file():
    """Create .env.example file."""
    env_example_content = """# Copy this file to .env and fill in your actual API keys

# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Alternative name used in some notebooks
CHATGPT_KEY=your_openai_api_key_here

# Add other API keys as needed
# SPOTIFY_CLIENT_ID=your_spotify_client_id_here
# SPOTIFY_CLIENT_SECRET=your_spotify_client_secret_here
"""
    
    env_example_file = '.env.example'
    if not os.path.exists(env_example_file):
        with open(env_example_file, 'w') as f:
            f.write(env_example_content)
        print(f"✅ Created {env_example_file}")
    else:
        print(f"⚠️  {env_example_file} already exists, skipping creation")

def check_venv():
    """Check if virtual environment is activated."""
    return hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)

def main():
    print("🚀 Setting up podcast sentiment analysis project...")
    
    # Check if in virtual environment
    if not check_venv():
        print("⚠️  Warning: You are not in a virtual environment!")
        print("   Recommended: source .venv/bin/activate")
        response = input("   Continue anyway? (y/N): ")
        if response.lower() != 'y':
            print("   Setup cancelled. Please activate your virtual environment and try again.")
            return
    else:
        print("✅ Virtual environment detected")
    
    # Create environment files
    create_env_file()
    create_env_example_file()
    
    # Test configuration
    try:
        from config import Config
        Config.validate_config()
        print("✅ Configuration validated successfully")
    except Exception as e:
        print(f"⚠️  Configuration validation failed: {e}")
        print("   Please check your .env file and update API keys")
    
    print("\n🎉 Setup complete!")
    print("\n📝 Next steps:")
    print("   1. Update your API keys in the .env file")
    print("   2. Start Jupyter: jupyter notebook")
    print("   3. Your notebooks will now use environment variables for API keys")

if __name__ == "__main__":
    main()