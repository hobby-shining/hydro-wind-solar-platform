# -*- coding: utf-8 -*-
import json, os, io, socket
from flask import Flask, render_template, jsonify, request, send_file
import pandas as pd

app = Flask(__name__)
DATA_DIR = os.path.join(os.path.dirname(__file__), 'static', 'data')

# Load static JSON data
with open(os.path.join(DATA_DIR, 'stations.json'), encoding='utf-8') as f:
    STATIONS = json.load(f)
with open(os.path.join(DATA_DIR, 'datasets.json'), encoding='utf-8') as f:
    DATASETS = json.load(f)
with open(os.path.join(DATA_DIR, 'mock_row_data.json'), encoding='utf-8') as f:
    MOCK = json.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/stations')
def api_stations():
    cat = request.args.get('category', '')
    zone = request.args.get('zone', '')
    result = STATIONS
    if cat:
        result = [s for s in result if s['category'] == cat]
    if zone:
        result = [s for s in result if s['zone'] == zone]
    return jsonify(result)

@app.route('/api/stations/<station_id>')
def api_station_detail(station_id):
    for s in STATIONS:
        if s['id'] == station_id:
            return jsonify(s)
    return jsonify({'error': 'Not found'}), 404

@app.route('/api/datasets')
def api_datasets():
    return jsonify(DATASETS)

@app.route('/api/dataset/<dataset_id>')
def api_dataset_detail(dataset_id):
    for ds in DATASETS:
        if ds['id'] == dataset_id:
            return jsonify(ds)
    return jsonify({'error': 'Not found'}), 404

@app.route('/api/dataset/<dataset_id>/preview')
def api_dataset_preview(dataset_id):
    rows = int(request.args.get('rows', 10))
    if dataset_id in MOCK:
        return jsonify(MOCK[dataset_id][:rows])
    return jsonify({'error': 'Not found'}), 404

@app.route('/api/dataset/<dataset_id>/download')
def api_dataset_download(dataset_id):
    fmt = request.args.get('format', 'csv')
    station_filter = request.args.get('station_id', '')
    if dataset_id not in MOCK:
        return jsonify({'error': 'Not found'}), 404

    rows = MOCK[dataset_id]
    if station_filter:
        rows = [r for r in rows if r.get('station_id') == station_filter]
        if not rows:
            rows = MOCK[dataset_id]  # fallback all

    df = pd.DataFrame(rows)
    if fmt == 'csv':
        output = io.BytesIO()
        df.to_csv(output, index=False, encoding='utf-8-sig')
        output.seek(0)
        return send_file(output, mimetype='text/csv', as_attachment=True,
                         download_name=f'{dataset_id}_data.csv')
    elif fmt == 'json':
        output = io.BytesIO()
        output.write(df.to_json(orient='records', force_ascii=False, indent=2).encode('utf-8'))
        output.seek(0)
        return send_file(output, mimetype='application/json', as_attachment=True,
                         download_name=f'{dataset_id}_data.json')
    elif fmt == 'xlsx':
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='data')
        output.seek(0)
        return send_file(output,
                         mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                         as_attachment=True, download_name=f'{dataset_id}_data.xlsx')
    elif fmt == 'parquet':
        output = io.BytesIO()
        df.to_parquet(output, index=False)
        output.seek(0)
        return send_file(output, mimetype='application/octet-stream', as_attachment=True,
                         download_name=f'{dataset_id}_data.parquet')
    return jsonify({'error': 'Unsupported format'}), 400

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('10.254.254.254', 1))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return '127.0.0.1'

if __name__ == '__main__':
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    local_ip = get_local_ip()
    print(f'\\n  ============================================')
    print(f'    水风光数据开放平台  v1.0')
    print(f'    Local:   http://127.0.0.1:{port}')
    print(f'    Network: http://{local_ip}:{port}')
    print(f'  ============================================\\n')
    app.run(host='0.0.0.0', port=port, debug=True)
