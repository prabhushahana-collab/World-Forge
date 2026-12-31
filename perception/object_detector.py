class ObjectDetector:
    """Detection adapter interface.

    This baseline does not claim trained-model detection. Supply detections from
    a real model or annotated source as dictionaries with id/category/position.
    """
    def normalize_detections(self, detections):
        normalized = []
        for index, item in enumerate(detections):
            if not isinstance(item, dict) or "position" not in item:
                raise ValueError("Each detection must include a position.")
            position = item["position"]
            if len(position) != 2:
                raise ValueError("Detection position must contain x and y.")
            normalized.append({
                "id": str(item.get("id", f"object-{index + 1}")),
                "category": str(item.get("category", "unknown")),
                "position": (int(position[0]), int(position[1])),
                "confidence": item.get("confidence"),
            })
        return normalized
