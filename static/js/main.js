document.addEventListener("DOMContentLoaded", () => {
    // 1. Generic Scroll Observe (Fade up)
    const observerOptions = { root: null, rootMargin: '0px 0px -50px 0px', threshold: 0.1 };
    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, observerOptions);

    document.querySelectorAll('.fade-up').forEach(el => observer.observe(el));

    // 2. Header Scroll Effect
    const header = document.querySelector('.header');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) header.classList.add('scrolled');
        else header.classList.remove('scrolled');
    });

    // 3. Number Counters (About Section)
    const counters = document.querySelectorAll('.counter');
    const counterObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if(entry.isIntersecting) {
                const target = entry.target;
                const endVal = parseInt(target.getAttribute('data-target'));
                let startVal = 0;
                const duration = 2000;
                const stepTime = 20;
                const steps = duration / stepTime;
                const increment = endVal / steps;

                const timer = setInterval(() => {
                    startVal += increment;
                    if(startVal >= endVal) {
                        target.innerText = endVal + "+";
                        clearInterval(timer);
                    } else {
                        target.innerText = Math.ceil(startVal) + "+";
                    }
                }, stepTime);
                
                counterObserver.unobserve(target); // Only animate once
            }
        });
    }, { threshold: 0.2 });
    
    counters.forEach(counter => counterObserver.observe(counter));

    // 4. Roadmap and Timeline Scroll Filling
    const roadmapSection = document.getElementById('roadmap');
    const roadmapFill = document.getElementById('roadmapFill');
    const roadmapPoints = document.querySelectorAll('.roadmap-step .roadmap-point');

    const timelineSection = document.getElementById('growth');
    const timelineFill = document.getElementById('timelineFill');
    const timelinePoints = document.querySelectorAll('.timeline-item .timeline-point');

    window.addEventListener('scroll', () => {
        const viewportHeight = window.innerHeight;
        
        // Roadmap Horizontal Fill
        if(roadmapSection && roadmapFill) {
            const rect = roadmapSection.getBoundingClientRect();
            // Start filling when the section is middle of screen
            if(rect.top < viewportHeight * 0.7 && rect.bottom > 0) {
                // calculate percentage
                let percentage = ((viewportHeight * 0.7 - rect.top) / rect.height) * 100;
                percentage = Math.max(0, Math.min(percentage, 100)); // clamp 0-100
                roadmapFill.style.width = percentage + "%";
                
                // Activate points
                roadmapPoints.forEach((point, idx) => {
                    const pointRect = point.getBoundingClientRect();
                    if(pointRect.left < window.innerWidth * (percentage / 100)) {
                        point.classList.add('active');
                    } else {
                        point.classList.remove('active');
                    }
                });
            }
        }

        // Timeline Vertical Fill
        if(timelineSection && timelineFill) {
            const rect = timelineSection.getBoundingClientRect();
            const fillStartPoint = viewportHeight * 0.6; // Where the "fill line" logic begins vertically
            if(rect.top < fillStartPoint && rect.bottom > 0) {
                let percentage = ((fillStartPoint - rect.top) / rect.height) * 100;
                percentage = Math.max(0, Math.min(percentage, 100));
                timelineFill.style.height = percentage + "%";
                
                // Activate points based on percentage height
                timelinePoints.forEach((point, idx) => {
                    // Quick heuristic based on dom order
                    const stepThreshold = (idx + 1) * (100 / timelinePoints.length) - 10;
                    if(percentage > stepThreshold) point.classList.add('active');
                    else point.classList.remove('active');
                });
            }
        }
    });

    // 5. Reviews Swiper Slider
    if(typeof Swiper !== 'undefined') {
        const swiper = new Swiper('.reviews-swiper', {
            slidesPerView: 1,
            spaceBetween: 40,
            loop: true,
            autoplay: {
                delay: 4000,
                disableOnInteraction: false,
                pauseOnMouseEnter: true
            },
            pagination: {
                el: '.swiper-pagination',
                clickable: true,
            },
            breakpoints: {
                768: {
                    slidesPerView: 1.5,
                    centeredSlides: true,
                },
                1024: {
                    slidesPerView: 2,
                    centeredSlides: false
                }
            }
        });
    }

    // 6. FAQ Accordion
    const faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(item => {
        const question = item.querySelector('.faq-question');
        question.addEventListener('click', () => {
            const isActive = item.classList.contains('active');
            
            // Close all
            faqItems.forEach(faq => faq.classList.remove('active'));

            // Open clicked if it wasn't active
            if (!isActive) item.classList.add('active');
        });
    });

    // 7. Burger Menu
    const burgerMenu = document.querySelector('.burger-menu');
    const navLinks = document.querySelector('.nav-links');
    if(burgerMenu && navLinks) {
        burgerMenu.addEventListener('click', () => {
            const isActive = navLinks.classList.contains('active');
            if(!isActive) {
                // Open menu
                navLinks.classList.add('active');
                burgerMenu.innerHTML = '<i class="ph ph-x"></i>';
            } else {
                // Close menu
                navLinks.classList.remove('active');
                burgerMenu.innerHTML = '<i class="ph ph-list"></i>';
            }
        });

        // Close menu when clicking a link
        navLinks.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
                burgerMenu.innerHTML = '<i class="ph ph-list"></i>';
            });
        });
    }
});
