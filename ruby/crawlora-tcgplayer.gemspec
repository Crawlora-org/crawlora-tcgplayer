require_relative "lib/crawlora/tcgplayer/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-tcgplayer"
  spec.version = Crawlora::Tcgplayer::VERSION
  spec.summary = "TCGplayer API client for Crawlora (9 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted TCGplayer API. Access trading-card search, sets, listings, price guides, price history, and sales. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-tcgplayer", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
