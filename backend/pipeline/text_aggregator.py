def aggregate_text(captions, scene_changes):
    """
    Aggregate captions: deduplicate and temporal ordering.
    captions: dict frame_name: caption
    scene_changes: list of frame indices where scenes change
    Returns list of unique descriptions in order.
    """
    descriptions = []
    current_scene = []
    
    frame_names = sorted(captions.keys())
    
    for i, frame_name in enumerate(frame_names):
        caption = captions[frame_name]
        current_scene.append(caption)
        
        # If scene change or last frame
        if i in scene_changes or i == len(frame_names) - 1:
            # Deduplicate within scene
            unique_captions = list(set(current_scene))
            # Combine into one description
            scene_desc = ". ".join(unique_captions)
            descriptions.append(scene_desc)
            current_scene = []
    
    return descriptions