#!/usr/bin/env python3
"""Test script to verify the lang attribute functionality for untranslated elements."""

import tempfile
import os
from pathlib import Path
from sphinx.application import Sphinx
from sphinx.util.docutils import docutils_namespace

def test_lang_attribute():
    """Test that untranslated elements get lang='en' attribute when language != 'en'."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        srcdir = Path(tmp_dir) / 'source'
        outdir = Path(tmp_dir) / 'build'
        doctreedir = outdir / '.doctrees'
        confdir = srcdir
        
        # Create directories
        srcdir.mkdir(parents=True)
        outdir.mkdir(parents=True)
        doctreedir.mkdir(parents=True)
        
        # Create a simple conf.py
        conf_content = '''
project = 'Test'
extensions = []
language = 'fr'  # French target language
translation_progress_classes = True
'''
        (confdir / 'conf.py').write_text(conf_content)
        
        # Create a simple RST file with some content
        rst_content = '''
Test Document
=============

This is a test paragraph that will be untranslated.

Another Paragraph
-----------------

This is another paragraph.
'''
        (srcdir / 'index.rst').write_text(rst_content)
        
        # Build the documentation
        with docutils_namespace():
            app = Sphinx(
                srcdir=str(srcdir),
                confdir=str(confdir), 
                outdir=str(outdir),
                doctreedir=str(doctreedir),
                buildername='html'
            )
            app.build()
        
        # Check the generated HTML
        html_file = outdir / 'index.html'
        if html_file.exists():
            html_content = html_file.read_text()
            print("Generated HTML content:")
            print("=" * 50)
            print(html_content)
            print("=" * 50)
            
            # Check if lang="en" appears in untranslated elements
            if 'lang="en"' in html_content:
                print("✓ SUCCESS: Found lang='en' attribute in HTML output")
                return True
            else:
                print("✗ FAILURE: No lang='en' attribute found in HTML output")
                return False
        else:
            print("✗ FAILURE: HTML file not generated")
            return False

if __name__ == "__main__":
    success = test_lang_attribute()
    exit(0 if success else 1)
