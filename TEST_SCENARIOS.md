# Geozones Module — Test Coverage Checklist

This checklist outlines the key positive, negative, boundary, UI, API, and integration scenarios proposed for testing the Geozones module.

**Status:**
- [x] Implemented automated test
- [ ] Proposed test scenario

## 1. Geozone Creation (UI)

### Positive scenarios
- [x] Create a Circle geozone and verify the success notification, saved data, and UI display.
- [x] Import a Polygon geozone using a GeoJSON file and verify the saved data and UI display.
- [ ] Create a Line geozone.
- [ ] Create a geozone using only the required fields.
- [ ] Verify that all available colors can be selected and correctly applied.
- [ ] Verify that all available border thickness values can be selected and applied.
- [ ] Configure the visibility zoom range, including minimum, maximum, and identical From/To values.
- [ ] Verify that Reset clears the form and drawn geometry.
- [ ] Verify that Cancel closes the form without creating a geozone.
- [ ] Verify that a created geozone appears in the list, can be found through search, and is displayed correctly on the map.

### Negative and boundary scenarios
- [ ] Attempt to save a geozone without a name or with whitespace-only input.
- [ ] Attempt to save a Circle, Polygon, or Line geozone without completing its geometry and verify that validation prevents creation.
- [ ] Set an invalid visibility range (From greater than To).
- [ ] Verify minimum and maximum length limits for geozone name and description fields.
- [ ] Verify handling of duplicate geozone names.
- [ ] Verify that repeated clicks on Save do not create duplicate geozones.

## 2. Geozone Editing and Drawing

### Positive scenarios
- [ ] Edit an existing geozone's name, description, color, border thickness and visibility range.
- [ ] Modify existing geozone geometry by changing a Circle's radius or adjusting the size and shape of a Polygon or Line.
- [ ] Move existing geozone geometry by dragging it to a new position.
- [ ] Remove a geometry point where supported and verify minimum geometry requirements.

### Negative scenarios
- [ ] Attempt to save an edited geozone with an empty name.
- [ ] Verify concurrent editing behavior when the same geozone is modified in two sessions.

## 3. GeoJSON Import

### Positive scenarios
- [x] Import a valid Polygon GeoJSON file.
- [ ] Import other supported geometry types, if available.
- [ ] Verify that coordinates are mapped correctly (longitude/latitude order).
- [ ] Verify file upload through the file picker and drag-and-drop, if supported.

### Negative scenarios
- [ ] Import an invalid or corrupted JSON file.
- [ ] Import a valid JSON file that does not follow the GeoJSON format.
- [ ] Import an empty file or unsupported file format.
- [ ] Verify handling of invalid coordinates and unsupported geometry types.
- [ ] Verify handling of oversized files and excessive numbers of vertices.
- [ ] Attempt to import a GeoJSON file containing multiple features and verify that
      unsupported multiple-feature imports are handled correctly.

## 4. Geozone List, Search, and Map Display

### Positive scenarios
- [ ] Verify Total geozones and On map counters.
- [ ] Search by full name, partial name, and different letter cases.
- [ ] Clear the search and verify that the list is restored.
- [ ] Toggle geozone visibility on the map and verify the On map counter.
- [ ] Verify that geozones remain correctly displayed after page reload.
- [ ] Filter geozones by type (All, Active, Inactive).
- [ ] Filter geozones by content (All, Empty, With objects).
- [ ] Apply multiple filters simultaneously.
- [ ] Verify the matching geozones counter after applying filters.
- [ ] Reset filters and verify default filter values.
- [ ] Verify that selected filters are applied after clicking Update list.

### Negative and boundary scenarios
- [ ] Search for a non-existing geozone and verify the empty-state message.
- [ ] Search using special characters and long input.
- [ ] Verify that inactive geozones are excluded when the Active filter is selected.
- [ ] Apply filters that return no matching geozones and verify the empty-state message.

## 5. Geozone Deactivation

### Positive scenarios
- [x] Deactivate Circle and Polygon geozones.
- [x] Verify the confirmation dialog and success notification.
- [x] Verify that deactivated geozones disappear from the active list and map.
- [ ] Verify that deactivated geozones remain available when inactive geozones are included.
- [ ] Cancel deactivation and verify that the geozone remains active.

### Negative scenarios
- [ ] Attempt to deactivate an already inactive geozone through the API.
- [ ] Attempt to deactivate a non-existing geozone.


## 6. Access Management (Access Granted)

### Positive scenarios
- [ ] Open the Add user dialog and verify the available services.
- [ ] Grant access to a user through a selected service.
- [ ] Verify that the granted access appears in the geozone details.
- [ ] Verify that the access counter is updated.
- [ ] Verify that user permissions correspond to the selected service.
- [ ] Verify that access can be revoked, if supported.

### Negative scenarios
- [ ] Attempt to grant the same access more than once.
- [ ] Close the dialog without selecting a service.
- [ ] Verify behavior when the user does not have permission to manage access.

## 7. API Testing

### Positive scenarios
- [x] Verify the API response and persisted data after Circle creation through the UI.
- [x] Verify the API response and persisted data after Polygon import through the UI.
- [x] Verify the inactive status of deactivated geozones through the API.
- [ ] Verify geozone creation through API for all supported geometry types.
- [ ] Verify GET list and GET by ID responses.
- [ ] Verify filtering, and sorting, where supported.
- [ ] Verify geozone update operations.
- [ ] Verify coordinate and radius precision after saving.

### Negative scenarios
- [ ] Verify authentication errors for missing or invalid tokens.
- [ ] Verify permission errors for unauthorized operations.
- [ ] Verify responses for non-existing geozone IDs.
- [ ] Verify validation of missing fields, invalid data types, and invalid geometry.
- [ ] Verify handling of invalid coordinates, radius, color, and visibility range.


## 8. UI and API Integration

- [x] Verify that a geozone created through the UI is persisted and retrievable through the API.
- [ ] Verify that a geozone created through the API appears in the UI.
- [ ] Verify that changes made to a geozone remain consistent between UI and API.
- [ ] Verify that geozone data persists after page reload and a new login.

## 9. Additional and Unverified Scenarios

The following areas require further investigation or confirmation of product requirements:

- [ ] Verify visibility behavior at different map zoom levels.
- [ ] Verify geozone interaction with object monitoring and entry/exit events.
- [ ] Verify geozone behavior in Events and Reports modules.
- [ ] Verify access permissions across related services.
- [ ] Verify localization in both supported languages.
- [ ] Verify cross-browser compatibility in Chrome, Firefox, and Safari.
- [ ] Verify localization and cross-browser compatibility.
- [ ] Verify error notifications and UI recovery after failed operations.
- [ ] Verify the geofence creation help section.

**Scope note:** Route creation is currently unavailable (marked as Coming soon) and is excluded from the current test scope. Additional geometry types, advanced access management, and API operations should be tested only after their availability and expected behavior are confirmed.