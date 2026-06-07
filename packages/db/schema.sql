CREATE TABLE IF NOT EXISTS countries (
    id char(36) PRIMARY KEY,
    slug varchar(80) NOT NULL,
    country_code varchar(8) NULL,
    name varchar(128) NOT NULL,
    locale varchar(16) NOT NULL,
    currency varchar(8) NOT NULL,
    created_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uq_countries_slug (slug),
    UNIQUE KEY uq_countries_country_code (country_code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS occupations (
    id char(36) PRIMARY KEY,
    slug varchar(160) NOT NULL,
    name varchar(255) NOT NULL,
    also_known_as json NULL,
    industry varchar(255) NULL,
    skill_level varchar(128) NULL,
    work_intensity varchar(128) NULL,
    suitable_for json NULL,
    created_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uq_occupations_slug (slug)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS occupation_country_profiles (
    id char(36) PRIMARY KEY,
    occupation_id char(36) NOT NULL,
    country_id char(36) NOT NULL,
    locale varchar(16) NOT NULL,
    currency varchar(8) NOT NULL,
    summary text NOT NULL,
    research_payload json NOT NULL,
    typical_tasks json NOT NULL,
    entry_pathways json NOT NULL,
    licensing_notes json NOT NULL,
    salary_notes json NOT NULL,
    demand_signals json NOT NULL,
    skills json NOT NULL,
    content_caveats json NOT NULL,
    created_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_profiles_occupation
        FOREIGN KEY (occupation_id) REFERENCES occupations(id) ON DELETE CASCADE,
    CONSTRAINT fk_profiles_country
        FOREIGN KEY (country_id) REFERENCES countries(id) ON DELETE CASCADE,
    UNIQUE KEY uq_profiles_occupation_country (occupation_id, country_id),
    INDEX idx_profiles_country_occupation (country_id, occupation_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS generation_jobs (
    id char(36) PRIMARY KEY,
    occupation_country_profile_id char(36) NOT NULL,
    job_type varchar(64) NOT NULL,
    status enum('queued', 'running', 'completed', 'failed') NOT NULL,
    input_payload json NOT NULL,
    output_path varchar(1024) NULL,
    error_message text NULL,
    started_at timestamp NULL,
    completed_at timestamp NULL,
    created_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_generation_jobs_profile
        FOREIGN KEY (occupation_country_profile_id) REFERENCES occupation_country_profiles(id) ON DELETE CASCADE,
    INDEX idx_generation_jobs_profile_status (occupation_country_profile_id, status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS content_outputs (
    id char(36) PRIMARY KEY,
    generation_job_id char(36) NOT NULL,
    occupation_country_profile_id char(36) NOT NULL,
    output_type varchar(64) NOT NULL,
    output_format varchar(32) NOT NULL,
    title varchar(255) NULL,
    description text NULL,
    tags json NULL,
    thumbnail_text varchar(255) NULL,
    body longtext NULL,
    payload json NULL,
    file_path varchar(1024) NULL,
    created_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_content_outputs_generation_job
        FOREIGN KEY (generation_job_id) REFERENCES generation_jobs(id) ON DELETE CASCADE,
    CONSTRAINT fk_content_outputs_profile
        FOREIGN KEY (occupation_country_profile_id) REFERENCES occupation_country_profiles(id) ON DELETE CASCADE,
    UNIQUE KEY uq_content_outputs_job_type (generation_job_id, output_type),
    INDEX idx_content_outputs_profile_type (occupation_country_profile_id, output_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS sources (
    id char(36) PRIMARY KEY,
    occupation_country_profile_id char(36) NOT NULL,
    source_name varchar(255) NOT NULL,
    source_type varchar(64) NOT NULL,
    url varchar(1024) NULL,
    notes text NULL,
    priority int NOT NULL DEFAULT 100,
    created_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_sources_profile
        FOREIGN KEY (occupation_country_profile_id) REFERENCES occupation_country_profiles(id) ON DELETE CASCADE,
    UNIQUE KEY uq_sources_profile_name (occupation_country_profile_id, source_name),
    INDEX idx_sources_profile_priority (occupation_country_profile_id, priority)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
