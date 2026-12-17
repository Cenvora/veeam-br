use std::collections::HashMap;
use std::sync::OnceLock;

use crate::generated::OPERATIONS;
use crate::version::ApiVersion;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ParamLocation {
    Path,
    Query,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum BodyKind {
    None,
    Json,
    Form,
    Binary,
    Multipart,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ResponseKind {
    Json,
    Binary,
    Empty,
}

#[derive(Debug)]
pub struct Param {
    /// Name on the wire, as in the spec (`nameFilter`).
    pub name: &'static str,
    /// snake_case alias accepted from the bindings (`name_filter`).
    pub snake: &'static str,
    pub location: ParamLocation,
    pub required: bool,
    pub since: ApiVersion,
    pub until: ApiVersion,
}

/// One REST operation, merged across every spec this build was generated from.
#[derive(Debug)]
pub struct Operation {
    pub id: &'static str,
    pub snake: &'static str,
    pub method: &'static str,
    pub path: &'static str,
    pub tag: &'static str,
    pub body: BodyKind,
    pub body_required: bool,
    pub response: ResponseKind,
    /// First API version that has this operation.
    pub since: ApiVersion,
    /// Last API version (of those this build knows) that has it.
    pub until: ApiVersion,
    pub params: &'static [Param],
}

impl Operation {
    /// Look up by operation id (`GetAllJobs`) or its snake_case form (`get_all_jobs`).
    pub fn find(name: &str) -> Option<&'static Operation> {
        if let Ok(i) = OPERATIONS.binary_search_by(|op| op.id.cmp(name)) {
            return Some(&OPERATIONS[i]);
        }
        static BY_SNAKE: OnceLock<HashMap<&'static str, &'static Operation>> = OnceLock::new();
        BY_SNAKE
            .get_or_init(|| OPERATIONS.iter().map(|op| (op.snake, op)).collect())
            .get(name)
            .copied()
    }

    pub fn all() -> &'static [Operation] {
        OPERATIONS
    }

    pub fn param(&self, key: &str) -> Option<&'static Param> {
        self.params.iter().find(|p| p.name == key || p.snake == key)
    }

    pub fn available_in(&self, v: ApiVersion) -> bool {
        // A version newer than any spec we have keeps what the newest spec had.
        self.since <= v && (self.until >= v || self.until == ApiVersion::latest())
    }

    pub fn is_paginated(&self) -> bool {
        self.param("skip").is_some() && self.param("limit").is_some()
    }
}

impl Param {
    pub fn available_in(&self, v: ApiVersion) -> bool {
        self.since <= v && (self.until >= v || self.until == ApiVersion::latest())
    }
}
