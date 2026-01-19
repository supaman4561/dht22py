# dht22py

dht22で温湿度計を計測するための python スクリプト

## 構成

```mermaid
graph LR
    A[DHT22センサー] -->|GPIO経由| B[Raspberry Pi]
    B -->|ホスト| C[Kubernetes Cluster]
    C -->|スケジュール実行| D[CronJob]
    D -->|起動| E[Python Script]
    E -->|データ読み取り| A
    E -->|データ書き込み| F[(InfluxDB)]
    F -->|データ取得| G[Grafana]
    G -->|可視化| H[ダッシュボード]

    style A fill:#90EE90
    style E fill:#87CEEB
    style F fill:#FFB6C1
    style G fill:#DDA0DD
```

## CI/CD セットアップ

### GitHub Actionsの設定

このリポジトリはGitHub Actionsを使用して自動的にDockerイメージとHelm ChartをHarborにビルド・公開します。

**必要なSecrets（GitHubリポジトリの Settings > Secrets and variables > Actions に設定）：**

- `HARBOR_ROBOT_USERNAME`: HarborのRobot Accountユーザー名
- `HARBOR_ROBOT_PASSWORD`: HarborのRobot Accountパスワード

**動作：**
- ブランチへのpush: ブランチ名をタグとして使用（例: `main`）
- タグのpush: タグ名をそのまま使用（例: `v0.1.0` → `0.1.0`）
- Pull Request: ビルド・プッシュをスキップ

**ビルド対象：**
- Dockerイメージ: ARM64アーキテクチャのみ（Raspberry Pi用）
- Helm Chart: OCI形式でHarborにプッシュ

**リリース方法：**
```bash
# バージョンタグを作成してプッシュ
git tag v0.1.0
git push origin v0.1.0

# または、ブランチにプッシュ
git push origin main
```

## Helm Chart

このリポジトリには、Kubernetesクラスター上でDHT22センサーリーダーをデプロイするためのHelm Chartが含まれています。

### チャートの使用方法

別のリポジトリからこのチャートを参照してデプロイできます。

**Helmfileでの参照例：**

```yaml
# Git経由
chart: git+https://github.com/supaman4561/dht22py@chart?ref=main

# OCI Registry (Harbor)
chart: oci://harbor.example.com/library/dht22py
version: 0.1.0
```

### 主な設定項目 (values.yaml)

- `image.repository`: Dockerイメージのレジストリパス
- `image.tag`: イメージタグ
- `schedule`: CronJobの実行スケジュール（デフォルト: 5分ごと）
- `nodeSelector`: デプロイ先のノード指定（Raspberry Piのホスト名）
- `gpioAccessMode`: GPIO アクセス方法（"hostpath" または "privileged"）
- `influxdb.*`: InfluxDB接続設定

詳細は `chart/values.yaml` を参照してください。

## 手動ビルド

GitHub Actionsを使用せず、手動でDockerイメージをビルドする場合：

```bash
# Raspberry Pi上でビルド
docker build -t <your-registry>/dht22py:latest .

# レジストリにプッシュ
docker push <your-registry>/dht22py:latest
```

