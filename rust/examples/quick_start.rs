use crawlora_motogp::{Client, ModelMotogpArrayResponseDoc, MotogpSeasonsParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.motogp.seasons(Default::default()).await?;
    let data: ModelMotogpArrayResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
