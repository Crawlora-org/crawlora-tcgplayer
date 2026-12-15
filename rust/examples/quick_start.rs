use crawlora_tcgplayer::{Client, ModelTcgplayerSearchResponseDoc, TcgplayerSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .tcgplayer
        .search(TcgplayerSearchParams {
            q: Some("Pikachu".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelTcgplayerSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
