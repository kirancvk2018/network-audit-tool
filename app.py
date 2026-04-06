"""
Network Configuration Audit Tool — Flask Backend
Provides REST endpoints for device listing, configuration viewing, and compliance auditing.
"""

from flask import Flask, jsonify, send_from_directory
from data import DEVICES, get_device, get_config, run_audit

app = Flask(__name__, static_folder="static")


@app.route("/")
def index():
    """Serve the frontend dashboard."""
    return send_from_directory("static", "index.html")


@app.route("/devices")
def list_devices():
    """GET /devices — return all network devices."""
    return jsonify(DEVICES)


@app.route("/config/<int:device_id>")
def device_config(device_id):
    """GET /config/<id> — return mock configuration for a device."""
    device = get_device(device_id)
    if device is None:
        return jsonify({"error": "Device not found"}), 404

    config = get_config(device_id)
    if config is None:
        return jsonify({"error": "Configuration not available"}), 404

    return jsonify(
        {
            "device_id": device_id,
            "hostname": device["hostname"],
            "config": config,
        }
    )


@app.route("/audit/<int:device_id>")
def audit_device(device_id):
    """GET /audit/<id> — run compliance audit and return findings."""
    device = get_device(device_id)
    if device is None:
        return jsonify({"error": "Device not found"}), 404

    result = run_audit(device_id)
    if result is None:
        return jsonify({"error": "Audit failed — no configuration available"}), 404

    result["hostname"] = device["hostname"]
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
