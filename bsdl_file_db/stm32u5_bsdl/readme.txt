************************************************************************************
* @file    readme.txt                                                              *
* @author  MCD Application Team                                                    *
* @version V2.2                                                                    *
* @date    24-October-2025                                                         *
* @brief   Boundary Scan Description Language(BSDL) files for the STM32U5 MCUs.    *
************************************************************************************
* COPYRIGHT(c) 2025 STMicroelectronics                                             * 
*                                                                                  *
* Redistribution and use in source and binary forms, with or without modification, *
* are permitted provided that the following conditions are met:                    *
*   1. Redistributions of source code must retain the above copyright notice,      *
*      this list of conditions and the following disclaimer.                       *
*   2. Redistributions in binary form must reproduce the above copyright notice,   *
*      this list of conditions and the following disclaimer in the documentation   *
*      and/or other materials provided with the distribution.                      *
*   3. Neither the name of STMicroelectronics nor the names of its contributors    *
*      may be used to endorse or promote products derived from this software       *
*      without specific prior written permission.                                  *
*                                                                                  *
* THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"      *
* AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE        *
* IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE   *
* DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE     *
* FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL       *
* DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR       *
* SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER       *
* CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,    *
* OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE    *
* OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.             *
************************************************************************************
    
=======================
How to use BSDL Files :
=======================

The STM32U5 MCUs integrate two serially connected JTAG TAPs, the boundary scan
TAP (IR is 5-bit wide) and the CortexMx TAP (IR is 4-bit wide).

The package contains :

   + A BSDL File for the CortexMx TAP and is common to all STM32U5 devices
   + Boundary scan BSDL Files for each STM32U575_585 devices on different packages :
          
	  o LQFP48
	  o LQFP64
	  o LQFP100
	  o LQFP144
	  o UFBGA132
	  o UFBGA169
	  o UFQFPN48

   + Boundary scan BSDL Files for each STM32U575_585_SMPS devices on different packages :
          
	  o LQFP48
	  o LQFP64
	  o LQFP100
	  o LQFP144
	  o UFBGA132
	  o UFBGA169
	  o UFQFPN48
	  o WLCSP90

   + Boundary scan BSDL Files for each STM32U535_545 devices on different packages :
         
	  o LQFP100
	  o UFBGA100
          o UFBGA64
          o LQFP64
          o LQFP48/UFQFPN48

   + Boundary scan BSDL Files for each STM32U535_545_SMPS devices on different packages :

          o LQFP100
          o UFBGA100
          o WLCSP72
          o UFBGA64
          o LQFP64
          o WLCSP56
          o LQFP48/UFQFPN48

 + Boundary scan BSDL Files for each STM32U595_U599_5A5_5A9 devices on different packages :
         
	  o TFBGA169
	  o LQFP144
          o UFBGA132
          o LQFP100
          o LQFP64

   + Boundary scan BSDL Files for each STM32U595_U599_5A5_5A9_SMPS devices on different packages :

          o TFBGA216_DSI
          o WLCSP208_DSI
          o TFBGA169
          o WLCSP150_DSI
          o WLCSP150
          o LQFP144
          o UFBGA132
          o LQFP100
          o LQFP64

   + Boundary scan BSDL Files for each STM32U5F7_5G7 device on different packages :
  
	  o LQFP100

   + Boundary scan BSDL Files for each STM32U5F7_5G7_SMPS device on different packages :

	  o LQFP100

   + Boundary scan BSDL Files for each STM32U5F9_5G9_DSI_SMPS device on different packages :

	  o TFBGA216
	  o WLCSP208
	  o LQFP144
	  o UFBGA144
	  o LQFP100
	  
       
	

In order to run boundary scan, always provide two BSDL files to your JTAG Boundary scan tool:
the "CortexMx.bsd" and your selected "STM32xx_device_Package.bsd".  

WARNING : Do not combine both BSDL files in a single TAP with 9-bit wide !

For more details on the internal TAPs description refer to the Reference Manual
of the selected STM32xxxx device , Section : JTAG TAP connection.
=========================
* V2.2 - 24-October-2025 
=========================
 + Updated the STM32U575_U585_LQFP144 file.

=========================
* V2.1 - 10-January-2025 
=========================
 + Updated the CortexMx.bsd file by changing IDCODE = XBA00477 to IDCODE = XBA04477

========================
* V2.0 - 29-October-2024
========================

 + Added the BSDL files for STM32U5F7_5G7 devices.
 + Added the BSDL files for STM32U5F7_5G7_SMPS devices.
 + Added the BSDL files for STM32U5F9_5G9_DSI_SMPS devices.
 + Updated WLCSP56_SMPS BSDL file for STM32U535_545 devices.

=========================
* V1.3 19-May-2023 
=========================
 + Updated LQFP48/UFQFPN48,LQFP64,LQFP100,UFBGA64 and UFBGA100 BSDL files for STM32U535_545 devices.
 + Updated LQFP48/UFQFPN48,LQFP64,LQFP100,UFBGA64,UFBGA100,WLCSP56 and WLCSP72 BSDL files for STM32U535_545_SMPS devices.
 + Updated TFBGA169,LQFP144,UFBGA132,LQFP100 and LQFP64 BSDL files for STM32U595_599_5A5_5A9 devices.
 + Updated TFBGA216_DSI,WLCSP208_DSI,TFBGA169,WLCSP150_DSI,WLCSP150,LQFP144,UFBGA132,LQFP100 and LQFP64 BSDL files for STM32U595_599_5A5_5A9_SMPS devices.

=========================
* V1.2 - 24-Feb-2023 
=========================
 + Added the  BSDL files for STM32U535_545 devices
 + Added the  BSDL files for STM32U595_599_5A5_5A9 devices

=========================
* V1.1 - 22-August-2022 
=========================
 + Added the CortexMx.bsd file 
 + Updated WLCSP90 BSDL file for STM32U575_585_SMPS devices.

=========================
* V1.0 - 02-July-2021 
=========================
 + Created with BSDL files for STM32U575_585 devices.
 + Created with BSDL files for STM32U575_585_SMPS devices.

******************* (C) COPYRIGHT 2025 STMicroelectronics *****END OF FILE
