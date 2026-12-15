require "json"
require "net/http"
require "uri"

module Crawlora
  module Tcgplayer
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"tcgplayer-filters": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-filters", "method": "GET", "params": [{"description": "Product line url_name from tcgplayer-product-lines; give this or id", "in": "query", "name": "product_line", "type": "string", "x-example": "pokemon"}, {"description": "TCGplayer product id from tcgplayer-search; give this or product_line", "in": "query", "name": "id", "type": "integer", "x-example": 684332}], "path": "/tcgplayer/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_line", "type": "string"}, {"in": "query", "name": "id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-listings": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-listings", "method": "GET", "params": [{"description": "TCGplayer product id from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 243172}, {"description": "Condition filter", "enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged"], "in": "query", "name": "condition", "type": "string", "x-example": "near-mint"}, {"description": "Exact printing label such as Normal or Foil; see facets.printings", "in": "query", "name": "printing", "type": "string", "x-example": "Foil"}, {"description": "Exact language label such as English; see facets.languages", "in": "query", "name": "language", "type": "string", "x-example": "English"}, {"description": "Sort field; omit for TCGplayer's own order", "enum": ["price", "price-with-shipping"], "in": "query", "name": "sort", "type": "string", "x-example": "price"}, {"description": "Sort direction, needs sort; default asc", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string", "x-example": "asc"}, {"description": "Page size, 1 to 50; defaults to 24", "in": "query", "name": "limit", "type": "integer", "x-example": 5}, {"description": "Listings to skip; offset plus limit must be 9999 or less", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/tcgplayer/listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "printing", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"enum": ["price", "price-with-shipping"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-price-guide", "method": "GET", "params": [{"description": "Numeric set id from tcgplayer-sets (the id field)", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 604}, {"description": "Page size, 1 to 500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Rows to skip; use the previous response's next_offset", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/tcgplayer/price-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-price-history": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-price-history", "method": "GET", "params": [{"description": "TCGplayer product id from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 42382}, {"description": "History window; defaults to quarter", "enum": ["month", "quarter", "semi-annual", "annual"], "in": "query", "name": "range", "type": "string", "x-example": "quarter"}], "path": "/tcgplayer/price-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["month", "quarter", "semi-annual", "annual"], "in": "query", "name": "range", "type": "string"}], "security": ["ApiKeyAuth"]}, "tcgplayer-product": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-product", "method": "GET", "params": [{"description": "TCGplayer product id (the number in tcgplayer.com/product/<id>), from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 243172}], "path": "/tcgplayer/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-product-lines": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-product-lines", "method": "GET", "params": [], "path": "/tcgplayer/product-lines", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "tcgplayer-sales": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-sales", "method": "GET", "params": [{"description": "TCGplayer product id from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 42382}, {"description": "Condition filter", "enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged", "unopened"], "in": "query", "name": "condition", "type": "string", "x-example": "near-mint"}, {"description": "Printing label of the product's product line, such as Normal, Foil, Holofoil or Reverse Holofoil; see tcgplayer-filters", "in": "query", "name": "variant", "type": "string", "x-example": "Reverse Holofoil"}, {"description": "Language label: English, Chinese (S), Chinese (T), French, German, Italian, Japanese, Korean, Portuguese, Russian or Spanish, limited to the languages of the product's line; see tcgplayer-filters", "in": "query", "name": "language", "type": "string", "x-example": "Japanese"}, {"description": "Listing type filter; default all", "enum": ["all", "with-photos", "without-photos"], "in": "query", "name": "listing_type", "type": "string", "x-example": "all"}], "path": "/tcgplayer/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged", "unopened"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "variant", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"enum": ["all", "with-photos", "without-photos"], "in": "query", "name": "listing_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "tcgplayer-search": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-search", "method": "GET", "params": [{"description": "Search text, up to 100 characters; optional when product_line is set", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Product line url_name from tcgplayer-product-lines, for example pokemon, magic, yugioh", "in": "query", "name": "product_line", "type": "string", "x-example": "pokemon"}, {"description": "Set url_name from tcgplayer-sets; needs product_line", "in": "query", "name": "set", "type": "string", "x-example": "base-set"}, {"description": "Exact product type label such as Cards or Booster Box; see facets.product_types", "in": "query", "name": "product_type", "type": "string", "x-example": "Cards"}, {"description": "Exact rarity label such as Holo Rare; see facets.rarities", "in": "query", "name": "rarity", "type": "string", "x-example": "Holo Rare"}, {"description": "Exact card type label such as Pokemon; see facets.card_types", "in": "query", "name": "card_type", "type": "string", "x-example": "Pokemon"}, {"description": "Minimum market price in US dollars", "in": "query", "name": "min_price", "type": "number", "x-example": 10}, {"description": "Maximum market price in US dollars", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "Sort field; omit for relevance", "enum": ["market-price", "lowest-price", "lowest-price-with-shipping", "median-price", "listings", "sales", "product-name"], "in": "query", "name": "sort", "type": "string", "x-example": "market-price"}, {"description": "Sort direction, needs sort; default desc (asc for product-name)", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string", "x-example": "desc"}, {"description": "Page size, 1 to 50; defaults to 24", "in": "query", "name": "limit", "type": "integer", "x-example": 5}, {"description": "Results to skip; offset plus limit must be 9999 or less", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/tcgplayer/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "product_line", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "rarity", "type": "string"}, {"in": "query", "name": "card_type", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["market-price", "lowest-price", "lowest-price-with-shipping", "median-price", "listings", "sales", "product-name"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-sets": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-sets", "method": "GET", "params": [{"description": "Product line url_name from tcgplayer-product-lines", "in": "query", "name": "product_line", "required": true, "type": "string", "x-example": "pokemon"}], "path": "/tcgplayer/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_line", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["tcgplayer-filters", "tcgplayer-listings", "tcgplayer-price-guide", "tcgplayer-price-history", "tcgplayer-product", "tcgplayer-product-lines", "tcgplayer-sales", "tcgplayer-search", "tcgplayer-sets"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-tcgplayer-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-filters', params, response_type: response_type)
      end
      define_method('listings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-listings', params, response_type: response_type)
      end
      define_method('price_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-price-guide', params, response_type: response_type)
      end
      define_method('price_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-price-history', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-product', params, response_type: response_type)
      end
      define_method('product_lines') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-product-lines', params, response_type: response_type)
      end
      define_method('sales') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-sales', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-search', params, response_type: response_type)
      end
      define_method('sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('tcgplayer-sets', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
