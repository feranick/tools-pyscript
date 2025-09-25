#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
***************************************************
* Convert from multiline string into single line
* By: Nicola Ferralis <feranick@hotmail.com>
* version v2025.09.25.1
***************************************************
'''
#print(__doc__)

from js import window, document, Blob, URL
from pyscript import fetch, document

async def convertSingleLine(event):
    output_div = document.querySelector("#output")
    output_div2 = document.querySelector("#output2")
    output_div.innerHTML = "Please wait..."
    multiLine = document.querySelector("#multiLineText").value
    singleLine = multiLine.replace('\n', '')
    output_div2.innerText = singleLine
    
    try:
        # The modern and preferred way (requires HTTPS/secure context)
        if window.navigator.clipboard:
            window.navigator.clipboard.writeText(singleLine)
            print("Copied to clipboard")
            output_div.innerText = "Copied via API"
        else:
            # Execute the copy command
            js.document.execCommand("copy")
            print("Copied via http")
            output_div.innerText = "Copied via http"
    except Exception as e:
        print("Failed")
        output_div.innerText = "Failed"
    

