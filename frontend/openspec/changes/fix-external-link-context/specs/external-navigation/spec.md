## ADDED Requirements

### Requirement: Separate external web navigation
Shared link and link-button controls SHALL open external HTTP(S) and protocol-relative web destinations in a separate browsing context with noopener and noreferrer. Unrelated rel attributes SHALL be preserved; callers SHALL NOT re-enable the opener or force same-context external navigation.

#### Scenario: Telegram or another web destination
- **WHEN** a visitor follows an external web link rendered by AppLink or AppButton
- **THEN** the anchor targets a separate context and preserves the originating site
- **AND** the destination has no opener relationship or referrer from the site

#### Scenario: Internal discussion and native contact actions
- **WHEN** a visitor follows a relative internal route, an enquiry anchor, email or telephone link
- **THEN** its existing routing or native-handler behavior is preserved without a forced new context

#### Scenario: Complete public link graph
- **WHEN** every public route is rendered
- **THEN** all external web anchors follow the same target/rel policy
- **AND** the existing primary enquiry form and its fail-closed receipt/privacy behavior are unchanged
