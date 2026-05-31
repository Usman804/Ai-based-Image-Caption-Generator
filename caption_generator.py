
import numpy as np

def generate_caption(image):
    '''
    Dummy caption generation function.
    Replace with trained model prediction logic.
    '''

    sample_captions = [
        "A man riding a bicycle on the road.",
        "A beautiful dog sitting on grass.",
        "People playing cricket in a field.",
        "A child holding a football.",
        "A group of friends standing together."
    ]

    random_index = np.random.randint(0, len(sample_captions))
    return sample_captions[random_index]
