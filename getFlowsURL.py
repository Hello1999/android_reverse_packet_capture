from mitmproxy import io

def extract_all_urls(flow_file_path, output_file='urls.txt'):
    urls = []

    with open(flow_file_path, 'rb') as file:
        reader = io.FlowReader(file)
        for flow in reader.stream():
            if flow.request:
                urls.append(flow.request.url)

    with open(output_file, 'w', encoding='utf-8') as f:
        for url in urls:
            f.write(url + '\n')
    print(f"✓ 已提取 {len(urls)} 个 URL 到 {output_file}")
    return urls

url = extract_all_urls('/home/jar/Desktop/android_reverse_packet_capture/mitms/jd.mimt')
 