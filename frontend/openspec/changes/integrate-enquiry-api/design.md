# Client integration design

The widget uses a pure configuration helper. Development defaults to /api/enquiries, proxied only to an explicit credential-free loopback origin. HTTP is accepted only with an explicit development context and the exact same loopback origin. Custom external endpoints do not silently inherit development enable/privacy bypasses.

Production retains configured endpoint/enable/privacy gates and credential-free HTTPS; requests omit cookies, reject redirects and have a timeout and owner cancellation. The current payload and Idempotency-Key are retained between unedited retries. Only {status: accepted, durable: true, id} is success. This means durable server acceptance, not inbox receipt.

Errors preserve fields and permit retry. Pending/success guards prevent accidental repeated requests. The server owns validation, persistence, limits, SMTP and delivery lifecycle; the client neither imports backend models nor stores server data in its form state. Backend provides the versioned API and the /api/enquiries compatibility route.
