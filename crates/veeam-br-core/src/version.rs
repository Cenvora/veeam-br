use std::fmt;
use std::str::FromStr;

use crate::Error;

/// A VBR REST API version as sent in the `x-api-version` header, e.g. `1.3-rev1`.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct ApiVersion {
    pub major: u16,
    pub minor: u16,
    pub rev: u16,
}

impl ApiVersion {
    pub const fn new(major: u16, minor: u16, rev: u16) -> Self {
        Self { major, minor, rev }
    }

    /// The newest version this build knows.
    pub fn latest() -> Self {
        *crate::generated::KNOWN_VERSIONS
            .last()
            .expect("at least one spec")
    }
}

impl fmt::Display for ApiVersion {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}.{}-rev{}", self.major, self.minor, self.rev)
    }
}

impl FromStr for ApiVersion {
    type Err = Error;

    fn from_str(s: &str) -> Result<Self, Error> {
        let bad = || {
            Error::Config(format!(
                "not an API version: {s:?} (expected e.g. 1.3-rev1)"
            ))
        };
        let s = s.trim().trim_start_matches('v');
        let (head, rev) = s.split_once("-rev").ok_or_else(bad)?;
        let (major, minor) = head.split_once('.').ok_or_else(bad)?;
        Ok(Self::new(
            major.parse().map_err(|_| bad())?,
            minor.parse().map_err(|_| bad())?,
            rev.parse().map_err(|_| bad())?,
        ))
    }
}
