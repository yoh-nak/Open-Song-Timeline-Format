// SPDX-License-Identifier: MIT
use std::error::Error;
use std::ffi::{c_char, c_void};
use std::io;
use std::os::windows::ffi::OsStrExt;
use std::path::Path;
use std::ptr;

pub type Symbol = unsafe extern "system" fn() -> isize;

#[link(name = "kernel32")]
extern "system" {
    fn LoadLibraryExW(path: *const u16, file: *mut c_void, flags: u32) -> *mut c_void;
    fn GetProcAddress(module: *mut c_void, name: *const c_char) -> Option<Symbol>;
    fn FreeLibrary(module: *mut c_void) -> i32;
}

pub struct Library(*mut c_void);

impl Library {
    pub fn load(path: &Path) -> io::Result<Self> {
        let absolute = path.canonicalize()?;
        let path: Vec<u16> = absolute.as_os_str().encode_wide().chain([0]).collect();
        const LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR: u32 = 0x100;
        const LOAD_LIBRARY_SEARCH_SYSTEM32: u32 = 0x800;
        // The UTF-16 path stays live, and canonicalize supplies an absolute path.
        let module = unsafe {
            LoadLibraryExW(path.as_ptr(), ptr::null_mut(),
                           LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32)
        };
        if module.is_null() {
            return Err(io::Error::last_os_error());
        }
        Ok(Self(module))
    }

    pub fn symbol(&self, name: &std::ffi::CStr) -> Result<Symbol, Box<dyn Error>> {
        // The module remains loaded for this lookup and while its callers invoke the result.
        unsafe { GetProcAddress(self.0, name.as_ptr()) }.ok_or_else(|| {
            format!("Package C export {} is unavailable: {}", name.to_string_lossy(),
                    io::Error::last_os_error()).into()
        })
    }
}

impl Drop for Library {
    fn drop(&mut self) {
        // The handle is owned by this instance and came from LoadLibraryExW.
        unsafe { FreeLibrary(self.0) };
    }
}
