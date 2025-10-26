import time
from codex_output.codex_semantic_chunking_refined import run_from_env, ChunkingConfig


if __name__ == "__main__":
    print("Starting semantic chunking process...")
    start_time = time.time()

    custom_config = ChunkingConfig(
        max_duration=90,                # Initial chunks can be up to 60s
        max_gap=20,                     # A pause of 20s forces a new chunk
        similarity_threshold=0.88,      # Merge if 88% similar (stricter)
        merge_window=2,                 # Look 2 chunks ahead for merging
        min_words_per_segment=3         # Ignore segments with < 3 words
    )
    
    try:

        processed_files = run_from_env(config=custom_config)
        
        end_time = time.time()
        print("\n--- Process Complete ---")
        print(f"Successfully processed {len(processed_files)} files.")
        print(f"Total time: {end_time - start_time:.2f} seconds")
        
    except RuntimeError as e:
        print(f"\n--- ERROR ---")
        print(f"Failed to run: {e}")
        print("Please ensure your .env file is set up correctly with PATH_JSON and PATH_SEM.")
    except Exception as e:
        print(f"\n--- UNEXPECTED ERROR ---")
        print(f"An error occurred: {e}")