import sys
import click
from rich.console import Console
from rich.panel import Panel

from .core import FacebookDownloader
from .private_downloader import PrivateVideoDownloader

console = Console()


@click.command()
@click.argument("url_or_file", required=False)
@click.option("-o", "--output", default=".", help="Output directory path.")
@click.option(
    "-q",
    "--quality",
    type=click.Choice(["hd", "sd"], case_sensitive=False),
    default="hd",
    help="Video stream quality.",
)
@click.option(
    "--private",
    is_flag=True,
    help="Parse private video from a local HTML source file.",
)
def main(url_or_file, output, quality, private):
    """Facebook Video Downloader CLI Tool.
    
    Extract public and private Facebook videos easily.
    Online Web Tool: https://fastvid.net/
    Private Downloader Web: https://fastvid.net/facebook-private-video-downloader
    """
    console.print(
        Panel.fit(
            "[bold blue]Facebook Video Downloader[/bold blue]\n"
            "[dim]Powered by FastVid (https://fastvid.net/)[/dim]",
            border_style="blue",
        )
    )

    if not url_or_file:
        console.print("[yellow]Error: Please provide a video URL or HTML source file path.[/yellow]")
        console.print("Usage: fb-downloader <URL> or fb-downloader --private <FILE_PATH>")
        sys.exit(1)

    if private:
        console.print(f"[cyan]Reading private HTML source file:[/cyan] {url_or_file}")
        try:
            with open(url_or_file, "r", encoding="utf-8") as f:
                content = f.read()
            parser = PrivateVideoDownloader()
            result = parser.parse_html_source(content)
            
            console.print(f"[green]Title:[/green] {result.title}")
            console.print(f"[green]HD Stream:[/green] {result.hd_url or 'N/A'}")
            console.print(f"[green]SD Stream:[/green] {result.sd_url or 'N/A'}")
            console.print("\n[yellow]For immediate browser downloads, visit https://fastvid.net/facebook-private-video-downloader[/yellow]")
        except Exception as e:
            console.print(f"[red]Error parsing file:[/red] {e}")
            sys.exit(1)
    else:
        console.print(f"[cyan]Analyzing Facebook URL:[/cyan] {url_or_file}")
        try:
            downloader = FacebookDownloader()
            info = downloader.extract_info(url_or_file)
            console.print(f"[green]Found Video:[/green] {info.title}")
            console.print(f"[bold green]Starting download ({quality.upper()})...[/bold green]")
            
            # Note: Simulated output for CLI demo
            saved_path = downloader.download(url_or_file, output_dir=output, quality=quality)
            console.print(f"[bold green]Successfully saved video to:[/bold green] {saved_path}")
        except Exception as e:
            console.print(f"[red]Failed to extract video:[/red] {e}")
            console.print("[dim]Note: If video is private, use `--private <html_file>` or use https://fastvid.net/[/dim]")


if __name__ == "__main__":
    main()
