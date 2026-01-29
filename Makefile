.PHONY: sieve sieve-preview sieve-with-music clean clean-intermediate times-tables times-tables-preview times-tables-with-music

# High quality render
sieve:
	uv run manim -qh sieve.py SieveOfEratosthenes
	@echo "Output: media/videos/sieve/1080p60/SieveOfEratosthenes.mp4"

# Low quality preview (faster)
sieve-preview:
	uv run manim -pql sieve.py SieveOfEratosthenes

# Render with background music
# Usage: make sieve-with-music MUSIC=path/to/music.mp3
sieve-with-music: sieve
	@if [ -z "$(MUSIC)" ]; then \
		echo "Error: Please provide MUSIC=path/to/music.mp3"; \
		exit 1; \
	fi
	ffmpeg -y -i media/videos/sieve/1080p60/SieveOfEratosthenes.mp4 \
		-i "$(MUSIC)" \
		-c:v copy \
		-c:a aac \
		-shortest \
		-map 0:v:0 \
		-map 1:a:0 \
		media/videos/sieve/1080p60/SieveOfEratosthenes_with_music.mp4
	@echo "Output: media/videos/sieve/1080p60/SieveOfEratosthenes_with_music.mp4"

# Clean up intermediate files (keeps final 1080p outputs)
clean-intermediate:
	rm -rf media/videos/*/480p15
	rm -rf media/videos/*/*/partial_movie_files
	rm -rf media/texts media/Tex
	@echo "Cleaned intermediate files. Final outputs preserved."

# Clean up all media files
clean:
	rm -rf media/

# Times Tables Visualization
.PHONY: times-tables times-tables-preview times-tables-with-music

times-tables:
	uv run manim -qh times_tables.py TimesTablesVisualization
	@echo "Output: media/videos/times_tables/1080p60/TimesTablesVisualization.mp4"

times-tables-preview:
	uv run manim -pql times_tables.py TimesTablesVisualization

# Render with background music (uses default music file, or override with MUSIC=path)
times-tables-with-music: times-tables
	ffmpeg -y -i media/videos/times_tables/1080p60/TimesTablesVisualization.mp4 \
		-i "$(or $(MUSIC),math-beat-2-214139.mp3)" \
		-c:v copy \
		-c:a aac \
		-shortest \
		-map 0:v:0 \
		-map 1:a:0 \
		media/videos/times_tables/1080p60/TimesTablesVisualization_with_music.mp4
	@echo "Output: media/videos/times_tables/1080p60/TimesTablesVisualization_with_music.mp4"
