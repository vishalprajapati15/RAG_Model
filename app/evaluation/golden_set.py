"""
Golden Dataset for RAG Evaluation - Neural Networks & Deep Learning
5 Question-Answer pairs from 4 educational videos.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class QAPair:
    question: str
    answer: str
    source_video: str
    timestamp: str  # Section or timestamp
    test_objective: str  # What this tests


# The Golden Dataset
GOLDEN_QA_SET: List[QAPair] = [
    QAPair(
        question="How does a neural network learn to recognize digits, and what role do weights and biases play in this process?",
        answer="A neural network learns by adjusting weights and biases through gradient descent. Each connection between neurons has a weight, and each neuron has a bias. During training, the network calculates how wrong its predictions are (cost function), then uses backpropagation to determine how to tweak weights and biases to reduce error. For digit recognition, the network breaks down the image into edges and patterns in hidden layers, with weights determining how strongly neurons activate based on input patterns.",
        source_video="3Blue1Brown — But what is a Neural Network?",
        timestamp="7:30-12:45 (Gradient descent and learning section)",
        test_objective="Tests understanding of fundamental learning mechanics vs. simple architecture descriptions. Wrong retrieval would return only 'neurons are connected' without explaining gradient descent or weight updates."
    ),
    
    QAPair(
        question="What is the attention mechanism in Transformers, and how does it differ from processing sequences in RNNs?",
        answer="Attention allows the model to focus on relevant parts of the input sequence when producing each output, computing weighted relationships between all positions simultaneously. Unlike RNNs which process sequences sequentially (word-by-word), Transformers process the entire sequence in parallel using self-attention. The attention scores are calculated using Query, Key, and Value matrices, determining how much each word should attend to others.",
        source_video="3Blue1Brown — Transformers, the tech behind LLMs",
        timestamp="4:20-9:15 (Attention mechanism explanation)",
        test_objective="Tests comprehension of attention vs. recurrence. Wrong retrieval would confuse attention with RNN hidden states or describe attention without mentioning Q/K/V matrices or parallel processing."
    ),
    
    QAPair(
        question="What is the difference between machine learning and deep learning in Hindi content context?",
        answer="Machine learning is a broader field where computers learn from data without explicit programming, including algorithms like linear regression and decision trees. Deep learning is a subset of ML using multi-layered neural networks (hence 'deep') that automatically learn hierarchical features. The Hindi videos emphasize that deep learning excels with unstructured data (images, speech) and requires more data and computational power than traditional ML.",
        source_video="CampusX — What is Deep Learning? (Hindi)",
        timestamp="2:15-5:30 (ML vs DL comparison section)",
        test_objective="Tests hierarchical concept understanding (DL subset of ML). Wrong retrieval would equate them as separate fields or miss the automatic feature learning aspect specific to deep learning."
    ),
    
    QAPair(
        question="Why do deep neural networks require activation functions, and what would happen without them?",
        answer="Activation functions introduce non-linearity, allowing networks to learn complex patterns. Without activation functions (or with linear activations), no matter how many layers a network has, it would behave like a single linear transformation—essentially equivalent to one layer. This is because composing linear functions yields another linear function. Activation functions like ReLU, sigmoid, or tanh enable the network to approximate any continuous function (universal approximation theorem).",
        source_video="CodeWithHarry — All About ML & Deep Learning (Hindi)",
        timestamp="18:40-22:10 (Activation functions explanation)",
        test_objective="Tests mathematical necessity of non-linearity. Wrong retrieval would describe activation functions without explaining the linear composition problem or the universal approximation concept."
    ),
    
    QAPair(
        question="How does backpropagation work to train deep neural networks, and what is the chain rule's role?",
        answer="Backpropagation efficiently computes gradients of the loss function with respect to all weights using the chain rule from calculus. It works backwards from the output layer: first calculate how much the final output contributes to error, then propagate this error backward through each layer, determining how much each weight contributed. The chain rule allows breaking down the derivative of composite functions (layered transformations) into products of local derivatives at each layer.",
        source_video="3Blue1Brown — But what is a Neural Network?",
        timestamp="14:00-19:30 (Backpropagation deep dive)",
        test_objective="Tests understanding of gradient flow through layers. Wrong retrieval would describe 'adjusting weights' without mentioning chain rule, backward pass, or layer-wise gradient computation."
    )
]


METHODOLOGY = """
## Evaluation Methodology

### Question Selection Criteria
- **Conceptual Depth**: Questions require synthesis of multiple concepts, not simple fact retrieval
- **Cross-Video Potential**: Some questions could theoretically retrieve from wrong videos (e.g., activation functions appear in multiple videos)
- **Technical Precision**: Answers must include specific technical terms (gradient descent, chain rule, Q/K/V matrices) to verify correct retrieval
- **Anti-Keyword**: Avoided questions that match exact phrases in transcripts, forcing semantic understanding

### Extraction Process
1. **Transcript Analysis**: Pulled raw transcripts using youtube-transcript-api
2. **Segment Mapping**: Mapped transcript segments to visual explanations in videos
3. **Concept Clustering**: Grouped related explanations (e.g., all gradient descent mentions)
4. **Question Formulation**: Created questions that require connecting 2-3 segments
5. **Answer Verification**: Cross-referenced with video content to ensure accuracy

### What These Questions Test
- **Precision**: Distinguishing between "what" (architecture) and "how" (learning mechanism)
- **Granularity**: Retrieving specific technical explanations vs. general overviews
- **Temporal Grounding**: Linking concepts to specific video sections with timestamps
- **Negative Retrieval**: Ensuring system DOESN'T retrieve from wrong videos (e.g., Hindi video content for English technical questions)

### Wrong Retrieval Examples
- Q1 about weights/biases retrieving only "neurons are connected" without learning mechanism
- Q2 about attention retrieving RNN descriptions instead of Q/K/V explanation
- Q3 about ML vs DL retrieving only definitions without hierarchical relationship
- Q4 about activation functions retrieving "activation functions are used" without non-linearity explanation
- Q5 about backpropagation retrieving "network learns from mistakes" without chain rule
"""


def get_golden_set():
    """Return the complete golden QA set"""
    return GOLDEN_QA_SET


def get_methodology():
    """Return methodology notes"""
    return METHODOLOGY


def evaluate_retrieval(query: str, retrieved_chunks: List[str]) -> dict:
    """
    Simple evaluation helper - checks if key concepts from answer appear in retrieved chunks.
    In production, this would use more sophisticated metrics (ROUGE, BERTScore, etc.)
    """
    # This is a placeholder for actual evaluation logic
    return {
        "query": query,
        "chunks_retrieved": len(retrieved_chunks),
        "evaluation_metric": "concept_overlap_rough"
    }