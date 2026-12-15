require "json"
require "net/http"
require "uri"

module Crawlora
  module Motogp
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
      {"motogp-bmw-award": {"bodyParam": null, "bodyRequired": false, "id": "motogp-bmw-award", "method": "GET", "params": [{"description": "Four-digit native season year; seasons discovery supplies observed years", "in": "query", "name": "season_year", "required": true, "type": "integer"}], "path": "/motogp/bmw-award", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "motogp-categories": {"bodyParam": null, "bodyRequired": false, "id": "motogp-categories", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "season_uuid", "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "event_uuid", "type": "string"}], "path": "/motogp/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_uuid", "type": "string"}, {"in": "query", "name": "event_uuid", "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-circuit-poles": {"bodyParam": null, "bodyRequired": false, "id": "motogp-circuit-poles", "method": "GET", "params": [{"description": "Native result-circuit UUID from result event metadata", "in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"description": "Native circuit-statistics category name", "enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "path": "/motogp/circuit-poles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-circuit-records": {"bodyParam": null, "bodyRequired": false, "id": "motogp-circuit-records", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "circuit_uuid", "required": true, "type": "string"}], "path": "/motogp/circuit-records", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "circuit_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-circuit-wins": {"bodyParam": null, "bodyRequired": false, "id": "motogp-circuit-wins", "method": "GET", "params": [{"description": "Native result-circuit UUID from result event metadata", "in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"description": "Native circuit-statistics category name", "enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "path": "/motogp/circuit-wins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-classifications": {"bodyParam": null, "bodyRequired": false, "id": "motogp-classifications", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "session_uuid", "required": true, "type": "string"}, {"default": false, "description": "Native test-session flag; defaults to false", "in": "query", "name": "test", "type": "boolean"}], "path": "/motogp/classifications", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_uuid", "required": true, "type": "string"}, {"in": "query", "name": "test", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "motogp-content-categories": {"bodyParam": null, "bodyRequired": false, "id": "motogp-content-categories", "method": "GET", "params": [{"description": "Four-digit source year; seasons discovery supplies published choices", "in": "query", "name": "season_year", "required": true, "type": "integer"}], "path": "/motogp/content/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "motogp-content-event": {"bodyParam": null, "bodyRequired": false, "id": "motogp-content-event", "method": "GET", "params": [{"description": "Content-event UUID; not a result-event UUID", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/content/events/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-content-events": {"bodyParam": null, "bodyRequired": false, "id": "motogp-content-events", "method": "GET", "params": [{"description": "Four-digit source season year", "in": "query", "name": "season_year", "required": true, "type": "integer"}], "path": "/motogp/content/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "motogp-entry-grid-options": {"bodyParam": null, "bodyRequired": false, "id": "motogp-entry-grid-options", "method": "GET", "params": [{"description": "Content-event UUID from content event discovery; this is a different namespace from result UUIDs", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/entry-grid-options/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-entry-list": {"bodyParam": null, "bodyRequired": false, "id": "motogp-entry-list", "method": "GET", "params": [{"description": "Result-event UUID from entry/grid options or event discovery", "in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"description": "Result-category UUID from that event's category discovery", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/entries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-event-files": {"bodyParam": null, "bodyRequired": false, "id": "motogp-event-files", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/event-files", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-events": {"bodyParam": null, "bodyRequired": false, "id": "motogp-events", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"description": "Native selector; omitted, true and false are distinct; true also includes the current weekend", "in": "query", "name": "is_finished", "type": "boolean"}], "path": "/motogp/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"in": "query", "name": "is_finished", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "motogp-latest-session": {"bodyParam": null, "bodyRequired": false, "id": "motogp-latest-session", "method": "GET", "params": [{"description": "Native numeric legacy_id from content category catalog", "enum": [-1, 1, 2, 3, 5, 7, 8, 9, 10, 19], "in": "query", "name": "category_legacy_id", "type": "integer"}, {"description": "Optional native sports-event kind", "enum": ["gp", "test"], "in": "query", "name": "event_kind", "type": "string"}], "path": "/motogp/content/sessions/latest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["-1", "1", "2", "3", "5", "7", "8", "9", "10", "19"], "in": "query", "name": "category_legacy_id", "type": "integer"}, {"enum": ["gp", "test"], "in": "query", "name": "event_kind", "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-next-live-session": {"bodyParam": null, "bodyRequired": false, "id": "motogp-next-live-session", "method": "GET", "params": [], "path": "/motogp/content/sessions/next-live", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-rider": {"bodyParam": null, "bodyRequired": false, "id": "motogp-rider", "method": "GET", "params": [{"description": "Riders API rider UUID from /motogp/riders", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/riders/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-rider-statistics": {"bodyParam": null, "bodyRequired": false, "id": "motogp-rider-statistics", "method": "GET", "params": [{"description": "Numeric rider legacy_id from /motogp/riders", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/motogp/riders/{id}/statistics", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-rider-stats": {"bodyParam": null, "bodyRequired": false, "id": "motogp-rider-stats", "method": "GET", "params": [{"description": "Numeric rider legacy_id from /motogp/riders", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/motogp/riders/{id}/stats", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-riders": {"bodyParam": null, "bodyRequired": false, "id": "motogp-riders", "method": "GET", "params": [{"description": "Content-category UUID from /motogp/content/categories", "in": "query", "name": "category_uuid", "type": "string"}], "path": "/motogp/riders", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_uuid", "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-seasons": {"bodyParam": null, "bodyRequired": false, "id": "motogp-seasons", "method": "GET", "params": [], "path": "/motogp/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-sessions": {"bodyParam": null, "bodyRequired": false, "id": "motogp-sessions", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/sessions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-standings-files": {"bodyParam": null, "bodyRequired": false, "id": "motogp-standings-files", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/standings-files", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-starting-grid": {"bodyParam": null, "bodyRequired": false, "id": "motogp-starting-grid", "method": "GET", "params": [{"description": "Native season_year from entry/grid options", "in": "query", "name": "season_year", "required": true, "type": "integer"}, {"description": "Exact native GP event shortname, up to four characters, from entry/grid options", "in": "query", "name": "shortname", "required": true, "type": "string"}, {"description": "Exact native category label from the same starting_grid option tuple", "in": "query", "name": "category_name", "required": true, "type": "string"}], "path": "/motogp/starting-grid", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}, {"in": "query", "name": "shortname", "required": true, "type": "string"}, {"in": "query", "name": "category_name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-team": {"bodyParam": null, "bodyRequired": false, "id": "motogp-team", "method": "GET", "params": [{"description": "Riders API team UUID from /motogp/teams", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/teams/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-teams": {"bodyParam": null, "bodyRequired": false, "id": "motogp-teams", "method": "GET", "params": [{"description": "Four-digit source season year", "in": "query", "name": "season_year", "required": true, "type": "integer"}, {"description": "Content-category UUID from /motogp/content/categories for the same season_year", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-world-standings": {"bodyParam": null, "bodyRequired": false, "id": "motogp-world-standings", "method": "GET", "params": [{"description": "Native standings entity", "enum": ["team", "constructor", "rider"], "in": "query", "name": "type", "required": true, "type": "string"}, {"description": "Result-season UUID from seasons discovery", "in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"description": "Result-category UUID from categories for the same season", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/world-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["team", "constructor", "rider"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["motogp-bmw-award", "motogp-categories", "motogp-circuit-poles", "motogp-circuit-records", "motogp-circuit-wins", "motogp-classifications", "motogp-content-categories", "motogp-content-event", "motogp-content-events", "motogp-entry-grid-options", "motogp-entry-list", "motogp-event-files", "motogp-events", "motogp-latest-session", "motogp-next-live-session", "motogp-rider", "motogp-rider-statistics", "motogp-rider-stats", "motogp-riders", "motogp-seasons", "motogp-sessions", "motogp-standings-files", "motogp-starting-grid", "motogp-team", "motogp-teams", "motogp-world-standings"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-motogp-ruby/0.1.0", transport: nil)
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

            define_method('bmw_award') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-bmw-award', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-categories', params, response_type: response_type)
      end
      define_method('circuit_poles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-circuit-poles', params, response_type: response_type)
      end
      define_method('circuit_records') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-circuit-records', params, response_type: response_type)
      end
      define_method('circuit_wins') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-circuit-wins', params, response_type: response_type)
      end
      define_method('classifications') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-classifications', params, response_type: response_type)
      end
      define_method('content_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-content-categories', params, response_type: response_type)
      end
      define_method('content_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-content-events', params, response_type: response_type)
      end
      define_method('content_event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-content-event', params, response_type: response_type)
      end
      define_method('latest_session') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-latest-session', params, response_type: response_type)
      end
      define_method('next_live_session') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-next-live-session', params, response_type: response_type)
      end
      define_method('entry_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-entry-list', params, response_type: response_type)
      end
      define_method('entry_grid_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-entry-grid-options', params, response_type: response_type)
      end
      define_method('event_files') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-event-files', params, response_type: response_type)
      end
      define_method('events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-events', params, response_type: response_type)
      end
      define_method('riders') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-riders', params, response_type: response_type)
      end
      define_method('rider') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-rider', params, response_type: response_type)
      end
      define_method('rider_statistics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-rider-statistics', params, response_type: response_type)
      end
      define_method('rider_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-rider-stats', params, response_type: response_type)
      end
      define_method('seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-seasons', params, response_type: response_type)
      end
      define_method('sessions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-sessions', params, response_type: response_type)
      end
      define_method('standings_files') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-standings-files', params, response_type: response_type)
      end
      define_method('starting_grid') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-starting-grid', params, response_type: response_type)
      end
      define_method('teams') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-teams', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-team', params, response_type: response_type)
      end
      define_method('world_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('motogp-world-standings', params, response_type: response_type)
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
