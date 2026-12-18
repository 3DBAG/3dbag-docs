.PHONY: help setup gen build serve preview clean

setup: ## Install the dependencies
	uv sync
	npm install

gen: ## Generate the attribute and layer documentation pages
	uv run scripts/generate_layers_docs.py . "nl"
	uv run scripts/generate_layers_docs.py . "en"
	uv run scripts/generate_attribute_doc.py --lang "nl" --root .
	uv run scripts/generate_attribute_doc.py --lang "en" --root .

build: gen ## Build the static site into ./dist
	npm run build

serve: gen ## Serve the site locally (live-reloaded) at http://localhost:4321
	npm run dev

preview: build ## Build and serve the built site (needed to test search)
	npm run preview

clean: ## Remove the build output
	rm -rf dist
