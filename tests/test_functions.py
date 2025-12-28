#!/usr/bin/env python3
"""
Test the core functions that might be causing issues
"""

def hex_to_rgba(hex_color, alpha):
    """Convert hex color to RGBA with alpha transparency"""
    hex_color = hex_color.lstrip('#')
    rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, {alpha})"

def test_functions():
    try:
        # Test hex_to_rgba function
        result = hex_to_rgba('#4A90E2', 0.25)
        print('✅ hex_to_rgba working:', result)
        
        # Test f-string with HTML
        color = '#4A90E2'
        bg_color = hex_to_rgba(color, 0.25)
        html = f'<div style="background: {bg_color};">Test</div>'
        print('✅ HTML f-string working:', len(html), 'characters')
        print('✅ Sample HTML:', html[:50] + '...')
        
        # Test persona integration
        from src.persona import get_persona_by_type
        persona = get_persona_by_type('freshie')
        persona_bg = hex_to_rgba(persona.ui_color, 0.25)
        print('✅ Persona color conversion:', persona_bg)
        
        print('✅ All functions working correctly')
        return True
        
    except Exception as e:
        print('❌ Function error:', e)
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_functions()