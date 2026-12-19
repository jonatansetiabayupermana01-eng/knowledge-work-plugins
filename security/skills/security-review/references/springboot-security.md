# Spring Boot review notes

Identify the matching SecurityFilterChain and the order of request matchers. Inspect default authorization behavior and the service method handling the resource. Where method annotations are used, confirm method security is enabled and the call passes through the enforcing component. Verify object and tenant checks at the data boundary.

Review authentication type before judging CSRF controls. Check credentialed CORS rules, token validation settings where applicable, DTO constraints, query binding, production management endpoints and log redaction. Verify which configuration profile is active.

Use a local integration test with the actual security filters and synthetic principals. Compare the expected outcome for a permitted role, an unrelated tenant and an anonymous request. Confirm rejected requests leave stored data unchanged.
