---
tags:
- sentence-transformers
- sentence-similarity
- feature-extraction
- dense
- generated_from_trainer
- dataset_size:337698
- loss:CosineSimilarityLoss
base_model: sentence-transformers/all-MiniLM-L6-v2
widget:
- source_sentence: I'm at my wit's end, homemade tools for autism
  sentences:
  - I notice that too complicated
  - I am in a village in public
  - affordable help for autism
- source_sentence: Can you help me with conversation skills starting ending?
  sentences:
  - I need help with hides in room
  - speaks but doesn't converse
  - What do I do when social skills problems?
- source_sentence: homemade tools during meals
  sentences:
  - can you help me at home
  - no therapist nearby at school
  - child won't try new foods
- source_sentence: setting boundaries saying no
  sentences:
  - child refuses to sleep
  - Why does she stopped talking?
  - my child is crying
- source_sentence: Rwanda emergency number
  sentences:
  - Why does estate planning?
  - parent support groups
  - crisis Rwanda
pipeline_tag: sentence-similarity
library_name: sentence-transformers
metrics:
- pearson_cosine
- spearman_cosine
model-index:
- name: SentenceTransformer based on sentence-transformers/all-MiniLM-L6-v2
  results:
  - task:
      type: semantic-similarity
      name: Semantic Similarity
    dataset:
      name: validation
      type: validation
    metrics:
    - type: pearson_cosine
      value: 0.9986654053304396
      name: Pearson Cosine
    - type: spearman_cosine
      value: 0.8659981287232623
      name: Spearman Cosine
---

# SentenceTransformer based on sentence-transformers/all-MiniLM-L6-v2

This is a [sentence-transformers](https://www.SBERT.net) model finetuned from [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2). It maps sentences & paragraphs to a 384-dimensional dense vector space and can be used for semantic textual similarity, semantic search, paraphrase mining, text classification, clustering, and more.

## Model Details

### Model Description
- **Model Type:** Sentence Transformer
- **Base model:** [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) <!-- at revision c9745ed1d9f207416be6d2e6f8de32d1f16199bf -->
- **Maximum Sequence Length:** 256 tokens
- **Output Dimensionality:** 384 dimensions
- **Similarity Function:** Cosine Similarity
<!-- - **Training Dataset:** Unknown -->
<!-- - **Language:** Unknown -->
<!-- - **License:** Unknown -->

### Model Sources

- **Documentation:** [Sentence Transformers Documentation](https://sbert.net)
- **Repository:** [Sentence Transformers on GitHub](https://github.com/huggingface/sentence-transformers)
- **Hugging Face:** [Sentence Transformers on Hugging Face](https://huggingface.co/models?library=sentence-transformers)

### Full Model Architecture

```
SentenceTransformer(
  (0): Transformer({'max_seq_length': 256, 'do_lower_case': False, 'architecture': 'BertModel'})
  (1): Pooling({'word_embedding_dimension': 384, 'pooling_mode_cls_token': False, 'pooling_mode_mean_tokens': True, 'pooling_mode_max_tokens': False, 'pooling_mode_mean_sqrt_len_tokens': False, 'pooling_mode_weightedmean_tokens': False, 'pooling_mode_lasttoken': False, 'include_prompt': True})
  (2): Normalize()
)
```

## Usage

### Direct Usage (Sentence Transformers)

First install the Sentence Transformers library:

```bash
pip install -U sentence-transformers
```

Then you can load this model and run inference.
```python
from sentence_transformers import SentenceTransformer

# Download from the 🤗 Hub
model = SentenceTransformer("sentence_transformers_model_id")
# Run inference
sentences = [
    'Rwanda emergency number',
    'crisis Rwanda',
    'Why does estate planning?',
]
embeddings = model.encode(sentences)
print(embeddings.shape)
# [3, 384]

# Get the similarity scores for the embeddings
similarities = model.similarity(embeddings, embeddings)
print(similarities)
# tensor([[ 1.0000,  0.9988, -0.0168],
#         [ 0.9988,  1.0000, -0.0141],
#         [-0.0168, -0.0141,  1.0000]])
```

<!--
### Direct Usage (Transformers)

<details><summary>Click to see the direct usage in Transformers</summary>

</details>
-->

<!--
### Downstream Usage (Sentence Transformers)

You can finetune this model on your own dataset.

<details><summary>Click to expand</summary>

</details>
-->

<!--
### Out-of-Scope Use

*List how the model may foreseeably be misused and address what users ought not to do with the model.*
-->

## Evaluation

### Metrics

#### Semantic Similarity

* Dataset: `validation`
* Evaluated with [<code>EmbeddingSimilarityEvaluator</code>](https://sbert.net/docs/package_reference/sentence_transformer/evaluation.html#sentence_transformers.evaluation.EmbeddingSimilarityEvaluator)

| Metric              | Value     |
|:--------------------|:----------|
| pearson_cosine      | 0.9987    |
| **spearman_cosine** | **0.866** |

<!--
## Bias, Risks and Limitations

*What are the known or foreseeable issues stemming from this model? You could also flag here known failure cases or weaknesses of the model.*
-->

<!--
### Recommendations

*What are recommendations with respect to the foreseeable issues? For example, filtering explicit content.*
-->

## Training Details

### Training Dataset

#### Unnamed Dataset

* Size: 337,698 training samples
* Columns: <code>sentence_0</code>, <code>sentence_1</code>, and <code>label</code>
* Approximate statistics based on the first 1000 samples:
  |         | sentence_0                                                                       | sentence_1                                                                       | label                                                          |
  |:--------|:---------------------------------------------------------------------------------|:---------------------------------------------------------------------------------|:---------------------------------------------------------------|
  | type    | string                                                                           | string                                                                           | float                                                          |
  | details | <ul><li>min: 4 tokens</li><li>mean: 9.33 tokens</li><li>max: 19 tokens</li></ul> | <ul><li>min: 3 tokens</li><li>mean: 8.25 tokens</li><li>max: 20 tokens</li></ul> | <ul><li>min: 0.0</li><li>mean: 0.51</li><li>max: 1.0</li></ul> |
* Samples:
  | sentence_0                                       | sentence_1                                                | label            |
  |:-------------------------------------------------|:----------------------------------------------------------|:-----------------|
  | <code>I notice that adult autism services</code> | <code>experienced autism professional</code>              | <code>1.0</code> |
  | <code>Please help, child isolates himself</code> | <code>prefers solitude at church</code>                   | <code>1.0</code> |
  | <code>child doesn't understand sarcasm</code>    | <code>I need help with I have no money for therapy</code> | <code>0.0</code> |
* Loss: [<code>CosineSimilarityLoss</code>](https://sbert.net/docs/package_reference/sentence_transformer/losses.html#cosinesimilarityloss) with these parameters:
  ```json
  {
      "loss_fct": "torch.nn.modules.loss.MSELoss"
  }
  ```

### Training Hyperparameters
#### Non-Default Hyperparameters

- `per_device_train_batch_size`: 16
- `num_train_epochs`: 2
- `eval_strategy`: steps
- `per_device_eval_batch_size`: 16
- `multi_dataset_batch_sampler`: round_robin

#### All Hyperparameters
<details><summary>Click to expand</summary>

- `per_device_train_batch_size`: 16
- `num_train_epochs`: 2
- `max_steps`: -1
- `learning_rate`: 5e-05
- `lr_scheduler_type`: linear
- `lr_scheduler_kwargs`: None
- `warmup_steps`: 0
- `optim`: adamw_torch_fused
- `optim_args`: None
- `weight_decay`: 0.0
- `adam_beta1`: 0.9
- `adam_beta2`: 0.999
- `adam_epsilon`: 1e-08
- `optim_target_modules`: None
- `gradient_accumulation_steps`: 1
- `average_tokens_across_devices`: True
- `max_grad_norm`: 1
- `label_smoothing_factor`: 0.0
- `bf16`: False
- `fp16`: False
- `bf16_full_eval`: False
- `fp16_full_eval`: False
- `tf32`: None
- `gradient_checkpointing`: False
- `gradient_checkpointing_kwargs`: None
- `torch_compile`: False
- `torch_compile_backend`: None
- `torch_compile_mode`: None
- `use_liger_kernel`: False
- `liger_kernel_config`: None
- `use_cache`: False
- `neftune_noise_alpha`: None
- `torch_empty_cache_steps`: None
- `auto_find_batch_size`: False
- `log_on_each_node`: True
- `logging_nan_inf_filter`: True
- `include_num_input_tokens_seen`: no
- `log_level`: passive
- `log_level_replica`: warning
- `disable_tqdm`: False
- `project`: huggingface
- `trackio_space_id`: trackio
- `eval_strategy`: steps
- `per_device_eval_batch_size`: 16
- `prediction_loss_only`: True
- `eval_on_start`: False
- `eval_do_concat_batches`: True
- `eval_use_gather_object`: False
- `eval_accumulation_steps`: None
- `include_for_metrics`: []
- `batch_eval_metrics`: False
- `save_only_model`: False
- `save_on_each_node`: False
- `enable_jit_checkpoint`: False
- `push_to_hub`: False
- `hub_private_repo`: None
- `hub_model_id`: None
- `hub_strategy`: every_save
- `hub_always_push`: False
- `hub_revision`: None
- `load_best_model_at_end`: False
- `ignore_data_skip`: False
- `restore_callback_states_from_checkpoint`: False
- `full_determinism`: False
- `seed`: 42
- `data_seed`: None
- `use_cpu`: False
- `accelerator_config`: {'split_batches': False, 'dispatch_batches': None, 'even_batches': True, 'use_seedable_sampler': True, 'non_blocking': False, 'gradient_accumulation_kwargs': None}
- `parallelism_config`: None
- `dataloader_drop_last`: False
- `dataloader_num_workers`: 0
- `dataloader_pin_memory`: True
- `dataloader_persistent_workers`: False
- `dataloader_prefetch_factor`: None
- `remove_unused_columns`: True
- `label_names`: None
- `train_sampling_strategy`: random
- `length_column_name`: length
- `ddp_find_unused_parameters`: None
- `ddp_bucket_cap_mb`: None
- `ddp_broadcast_buffers`: False
- `ddp_backend`: None
- `ddp_timeout`: 1800
- `fsdp`: []
- `fsdp_config`: {'min_num_params': 0, 'xla': False, 'xla_fsdp_v2': False, 'xla_fsdp_grad_ckpt': False}
- `deepspeed`: None
- `debug`: []
- `skip_memory_metrics`: True
- `do_predict`: False
- `resume_from_checkpoint`: None
- `warmup_ratio`: None
- `local_rank`: -1
- `prompts`: None
- `batch_sampler`: batch_sampler
- `multi_dataset_batch_sampler`: round_robin
- `router_mapping`: {}
- `learning_rate_mapping`: {}

</details>

### Training Logs
| Epoch  | Step  | Training Loss | validation_spearman_cosine |
|:------:|:-----:|:-------------:|:--------------------------:|
| 0.0237 | 500   | 0.2390        | 0.5452                     |
| 0.0474 | 1000  | 0.1698        | 0.6753                     |
| 0.0711 | 1500  | 0.1268        | 0.7495                     |
| 0.0948 | 2000  | 0.1007        | 0.7994                     |
| 0.1184 | 2500  | 0.0755        | 0.8136                     |
| 0.1421 | 3000  | 0.0617        | 0.8321                     |
| 0.1658 | 3500  | 0.0531        | 0.8379                     |
| 0.1895 | 4000  | 0.0409        | 0.8447                     |
| 0.2132 | 4500  | 0.0347        | 0.8544                     |
| 0.2369 | 5000  | 0.0286        | 0.8539                     |
| 0.2606 | 5500  | 0.0246        | 0.8529                     |
| 0.2843 | 6000  | 0.0213        | 0.8540                     |
| 0.3080 | 6500  | 0.0202        | 0.8580                     |
| 0.3316 | 7000  | 0.0187        | 0.8586                     |
| 0.3553 | 7500  | 0.0160        | 0.8573                     |
| 0.3790 | 8000  | 0.0150        | 0.8579                     |
| 0.4027 | 8500  | 0.0153        | 0.8594                     |
| 0.4264 | 9000  | 0.0121        | 0.8610                     |
| 0.4501 | 9500  | 0.0116        | 0.8600                     |
| 0.4738 | 10000 | 0.0096        | 0.8626                     |
| 0.4975 | 10500 | 0.0117        | 0.8621                     |
| 0.5212 | 11000 | 0.0106        | 0.8642                     |
| 0.5448 | 11500 | 0.0091        | 0.8639                     |
| 0.5685 | 12000 | 0.0089        | 0.8638                     |
| 0.5922 | 12500 | 0.0075        | 0.8638                     |
| 0.6159 | 13000 | 0.0082        | 0.8642                     |
| 0.6396 | 13500 | 0.0083        | 0.8639                     |
| 0.6633 | 14000 | 0.0068        | 0.8640                     |
| 0.6870 | 14500 | 0.0067        | 0.8646                     |
| 0.7107 | 15000 | 0.0063        | 0.8637                     |
| 0.7344 | 15500 | 0.0061        | 0.8642                     |
| 0.7580 | 16000 | 0.0068        | 0.8644                     |
| 0.7817 | 16500 | 0.0067        | 0.8654                     |
| 0.8054 | 17000 | 0.0053        | 0.8646                     |
| 0.8291 | 17500 | 0.0057        | 0.8652                     |
| 0.8528 | 18000 | 0.0052        | 0.8656                     |
| 0.8765 | 18500 | 0.0038        | 0.8654                     |
| 0.9002 | 19000 | 0.0042        | 0.8658                     |
| 0.9239 | 19500 | 0.0048        | 0.8655                     |
| 0.9476 | 20000 | 0.0035        | 0.8657                     |
| 0.9712 | 20500 | 0.0037        | 0.8646                     |
| 0.9949 | 21000 | 0.0037        | 0.8645                     |
| 1.0    | 21107 | -             | 0.8641                     |
| 1.0186 | 21500 | 0.0041        | 0.8658                     |
| 1.0423 | 22000 | 0.0034        | 0.8651                     |
| 1.0660 | 22500 | 0.0035        | 0.8653                     |
| 1.0897 | 23000 | 0.0043        | 0.8655                     |
| 1.1134 | 23500 | 0.0030        | 0.8655                     |
| 1.1371 | 24000 | 0.0031        | 0.8655                     |
| 1.1608 | 24500 | 0.0029        | 0.8652                     |
| 1.1844 | 25000 | 0.0037        | 0.8651                     |
| 1.2081 | 25500 | 0.0031        | 0.8653                     |
| 1.2318 | 26000 | 0.0035        | 0.8654                     |
| 1.2555 | 26500 | 0.0029        | 0.8656                     |
| 1.2792 | 27000 | 0.0040        | 0.8659                     |
| 1.3029 | 27500 | 0.0030        | 0.8657                     |
| 1.3266 | 28000 | 0.0022        | 0.8657                     |
| 1.3503 | 28500 | 0.0028        | 0.8656                     |
| 1.3740 | 29000 | 0.0029        | 0.8659                     |
| 1.3976 | 29500 | 0.0027        | 0.8659                     |
| 1.4213 | 30000 | 0.0029        | 0.8659                     |
| 1.4450 | 30500 | 0.0030        | 0.8659                     |
| 1.4687 | 31000 | 0.0021        | 0.8659                     |
| 1.4924 | 31500 | 0.0023        | 0.8659                     |
| 1.5161 | 32000 | 0.0031        | 0.8660                     |
| 1.5398 | 32500 | 0.0022        | 0.8660                     |
| 1.5635 | 33000 | 0.0026        | 0.8659                     |
| 1.5872 | 33500 | 0.0022        | 0.8659                     |
| 1.6108 | 34000 | 0.0028        | 0.8660                     |
| 1.6345 | 34500 | 0.0026        | 0.8660                     |
| 1.6582 | 35000 | 0.0020        | 0.8660                     |
| 1.6819 | 35500 | 0.0020        | 0.8660                     |
| 1.7056 | 36000 | 0.0018        | 0.8660                     |
| 1.7293 | 36500 | 0.0023        | 0.8660                     |
| 1.7530 | 37000 | 0.0021        | 0.8660                     |
| 1.7767 | 37500 | 0.0020        | 0.8660                     |
| 1.8004 | 38000 | 0.0018        | 0.8660                     |
| 1.8240 | 38500 | 0.0019        | 0.8660                     |
| 1.8477 | 39000 | 0.0023        | 0.8660                     |
| 1.8714 | 39500 | 0.0024        | 0.8660                     |
| 1.8951 | 40000 | 0.0015        | 0.8660                     |
| 1.9188 | 40500 | 0.0020        | 0.8660                     |
| 1.9425 | 41000 | 0.0018        | 0.8660                     |
| 1.9662 | 41500 | 0.0018        | 0.8660                     |
| 1.9899 | 42000 | 0.0022        | 0.8660                     |
| 2.0    | 42214 | -             | 0.8660                     |


### Framework Versions
- Python: 3.14.3
- Sentence Transformers: 5.3.0
- Transformers: 5.5.0
- PyTorch: 2.11.0+cpu
- Accelerate: 1.13.0
- Datasets: 4.8.4
- Tokenizers: 0.22.2

## Citation

### BibTeX

#### Sentence Transformers
```bibtex
@inproceedings{reimers-2019-sentence-bert,
    title = "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks",
    author = "Reimers, Nils and Gurevych, Iryna",
    booktitle = "Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing",
    month = "11",
    year = "2019",
    publisher = "Association for Computational Linguistics",
    url = "https://arxiv.org/abs/1908.10084",
}
```

<!--
## Glossary

*Clearly define terms in order to be accessible across audiences.*
-->

<!--
## Model Card Authors

*Lists the people who create the model card, providing recognition and accountability for the detailed work that goes into its construction.*
-->

<!--
## Model Card Contact

*Provides a way for people who have updates to the Model Card, suggestions, or questions, to contact the Model Card authors.*
-->