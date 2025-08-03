package com.yourname.codereview.controller;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestTemplate;

import java.util.Map;

@RestController
@RequestMapping("/review")
public class CodeReviewController {

    @Autowired
    private RestTemplate restTemplate;

    @PostMapping
    public ResponseEntity<String> reviewCode(@RequestBody Map<String, String> payload) {
        String code = payload.get("code");

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        HttpEntity<Map<String, String>> request = new HttpEntity<>(Map.of("code", code), headers);

        String response = restTemplate.postForObject(
                "http://localhost:5000/suggest", request, String.class
        );

        return ResponseEntity.ok(response);
    }
}
