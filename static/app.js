/* Network Configuration Audit Tool — Frontend Logic */

document.addEventListener("DOMContentLoaded", loadDevices);

function loadDevices() {
    fetch("/devices")
        .then(function (res) { return res.json(); })
        .then(function (devices) { renderDeviceTable(devices); })
        .catch(function (err) {
            document.getElementById("device-tbody").innerHTML =
                '<tr><td colspan="7" class="loading">Failed to load devices.</td></tr>';
            console.error("Error loading devices:", err);
        });
}

function renderDeviceTable(devices) {
    var tbody = document.getElementById("device-tbody");
    if (devices.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="loading">No devices found.</td></tr>';
        return;
    }

    var html = "";
    for (var i = 0; i < devices.length; i++) {
        var d = devices[i];
        var statusClass = d.status === "Active" ? "status-active" : "status-inactive";
        html += "<tr>" +
            "<td><strong>" + escapeHtml(d.hostname) + "</strong></td>" +
            "<td>" + escapeHtml(d.type) + "</td>" +
            "<td>" + escapeHtml(d.model) + "</td>" +
            "<td>" + escapeHtml(d.location) + "</td>" +
            "<td>" + escapeHtml(d.ip) + "</td>" +
            '<td><span class="status-badge ' + statusClass + '">' + escapeHtml(d.status) + "</span></td>" +
            "<td>" +
                '<button class="btn btn-config" onclick="viewConfig(' + d.id + ')">View Config</button>' +
                '<button class="btn btn-audit" onclick="runAudit(' + d.id + ')">Run Audit</button>' +
            "</td>" +
        "</tr>";
    }
    tbody.innerHTML = html;
}

function viewConfig(deviceId) {
    showDetail("Loading configuration…");
    fetch("/config/" + deviceId)
        .then(function (res) { return res.json(); })
        .then(function (data) {
            if (data.error) {
                showDetail("<p class='loading'>" + escapeHtml(data.error) + "</p>", "Error");
                return;
            }
            var title = "Configuration — " + escapeHtml(data.hostname);
            var body = '<pre class="config-block">' + escapeHtml(data.config) + "</pre>";
            showDetail(body, title);
        })
        .catch(function (err) {
            showDetail("<p class='loading'>Failed to load configuration.</p>", "Error");
            console.error(err);
        });
}

function runAudit(deviceId) {
    showDetail("Running compliance audit…");
    fetch("/audit/" + deviceId)
        .then(function (res) { return res.json(); })
        .then(function (data) {
            if (data.error) {
                showDetail("<p class='loading'>" + escapeHtml(data.error) + "</p>", "Error");
                return;
            }
            renderAuditResults(data);
        })
        .catch(function (err) {
            showDetail("<p class='loading'>Failed to run audit.</p>", "Error");
            console.error(err);
        });
}

function renderAuditResults(data) {
    var title = "Audit Results — " + escapeHtml(data.hostname);
    var passed = data.total_rules_checked - data.issues_found;

    var html = '<div class="audit-summary">' +
        '<div class="summary-card"><div class="label">Rules Checked</div><div class="value">' + data.total_rules_checked + "</div></div>" +
        '<div class="summary-card issues"><div class="label">Issues Found</div><div class="value">' + data.issues_found + "</div></div>" +
        '<div class="summary-card pass"><div class="label">Passed</div><div class="value">' + passed + "</div></div>" +
    "</div>";

    if (data.findings.length === 0) {
        html += '<div class="no-issues">All compliance checks passed.</div>';
    } else {
        for (var i = 0; i < data.findings.length; i++) {
            var f = data.findings[i];
            var sevClass = f.severity.toLowerCase();
            html += '<div class="finding-card severity-' + sevClass + '">' +
                '<div class="finding-header">' +
                    '<span class="rule-name">' + escapeHtml(f.rule_id) + " — " + escapeHtml(f.rule_name) + "</span>" +
                    '<span class="severity-tag ' + sevClass + '">' + escapeHtml(f.severity) + "</span>" +
                "</div>" +
                '<div class="finding-issue">' + escapeHtml(f.issue) + "</div>" +
                '<div class="finding-recommendation"><strong>Recommendation: </strong>' + escapeHtml(f.recommendation) + "</div>" +
            "</div>";
        }
    }

    showDetail(html, title);
}

function showDetail(bodyHtml, title) {
    var section = document.getElementById("detail-section");
    var titleEl = document.getElementById("detail-title");
    var bodyEl = document.getElementById("detail-body");

    titleEl.textContent = title || "Details";
    bodyEl.innerHTML = bodyHtml;
    section.classList.remove("hidden");
    section.scrollIntoView({ behavior: "smooth", block: "start" });
}

function closeDetail() {
    document.getElementById("detail-section").classList.add("hidden");
}

function escapeHtml(text) {
    var div = document.createElement("div");
    div.appendChild(document.createTextNode(text));
    return div.innerHTML;
}
