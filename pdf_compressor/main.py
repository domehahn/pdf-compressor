import click
from PyPDF2 import PdfReader, PdfWriter
from pathlib import Path


@click.command()
@click.argument('input_pdf', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output file path')
@click.option('--quality', '-q', type=click.Choice(['low', 'medium', 'high']), default='medium', help='Compression quality')
def cli(input_pdf, output, quality):
    """Compress a PDF file."""
    input_path = Path(input_pdf)
    
    if not output:
        output = input_path.stem + '_compressed.pdf'
    
    output_path = Path(output)
    
    try:
        reader = PdfReader(input_path)
        writer = PdfWriter()
        
        # Set compression level based on quality
        compression_level = {
            'low': True,
            'medium': True,
            'high': True
        }.get(quality, True)
        
        for page_num in range(len(reader.pages)):
            page = reader.pages[page_num]
            if compression_level:
                page.compress_content_streams()
            writer.add_page(page)
        
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)
        
        original_size = input_path.stat().st_size / (1024 * 1024)
        compressed_size = output_path.stat().st_size / (1024 * 1024)
        reduction = ((original_size - compressed_size) / original_size) * 100 if original_size > 0 else 0
        
        click.echo(f"✓ Compression complete!")
        click.echo(f"  Original size: {original_size:.2f} MB")
        click.echo(f"  Compressed size: {compressed_size:.2f} MB")
        click.echo(f"  Reduction: {reduction:.1f}%")
        click.echo(f"  Output: {output_path}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)
        raise click.Exit(1)


if __name__ == '__main__':
    cli()
